import os
import subprocess
import glob
import re
from PIL import Image
import imageio_ffmpeg

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

def optimize_images():
    # Collect all image base paths referenced in templates & CSS
    bases = set()
    for p in glob.glob("app/templates/*.html") + glob.glob("app/static/css/*.css"):
        txt = open(p, encoding="utf-8").read()
        for m in re.findall(r"/static/images/([A-Za-z0-9_./@-]+)\.(?:avif|webp|png|jpg)", txt):
            if not m.endswith("-mobile") and "favicon" not in m and "apple-touch-icon" not in m:
                bases.add(m)

    logo_bases = {
        "website_logo": 560,
        "website_logo_footer": 520,
        "website_logo_footer@1x": 260,
        "khandelia-logo-intro": 640,
        "NEW_logo": 512,
    }
    icon_max_w = 200  # 2x Retina for 60-100px icons

    total_before = 0
    total_after = 0

    for base in sorted(bases):
        # Find best high-res source (.png -> .webp -> .jpg)
        src = None
        for ext in (".png", ".jpg", ".webp"):
            cand = os.path.join("app/static/images", base + ext)
            if os.path.exists(cand):
                src = cand
                break
        if not src:
            continue

        with Image.open(src) as im:
            im = im.convert("RGBA") if im.mode in ("RGBA", "LA", "P") else im.convert("RGB")
            orig_w, orig_h = im.size

            is_logo = base in logo_bases
            is_icon = base.startswith("icons/")
            is_banner = ("banner" in base.lower() or "sunrise" in base.lower() or
                         "hero_video_poster" in base.lower() or "rocky-mountains" in base.lower() or
                         "field-processing-facility" in base.lower())

            if is_logo:
                target_w = min(orig_w, logo_bases[base])
                webp_q, avif_q = 90, 74
            elif is_icon:
                target_w = min(orig_w, icon_max_w)
                webp_q, avif_q = 86, 68
            elif is_banner:
                target_w = min(orig_w, 1920)
                webp_q, avif_q = 82, 62
            else:
                target_w = min(orig_w, 1280)
                webp_q, avif_q = 82, 62

            if orig_w > target_w:
                target_h = round(orig_h * (target_w / orig_w))
                im_main = im.resize((target_w, target_h), Image.Resampling.LANCZOS)
            else:
                im_main = im

            for fmt, ext, q in [("WEBP", ".webp", webp_q), ("AVIF", ".avif", avif_q)]:
                out_path = os.path.join("app/static/images", base + ext)
                tmp_path = out_path + ".tmp"
                old_sz = os.path.getsize(out_path) if os.path.exists(out_path) else 999999999
                if os.path.exists(out_path):
                    total_before += old_sz

                save_kwargs = {"quality": q}
                if fmt == "WEBP":
                    save_kwargs["method"] = 6
                elif fmt == "AVIF":
                    save_kwargs["speed"] = 4

                im_main.save(tmp_path, format=fmt, **save_kwargs)
                new_sz = os.path.getsize(tmp_path)
                if new_sz < old_sz or not os.path.exists(out_path):
                    os.replace(tmp_path, out_path)
                    total_after += new_sz
                    print(f"[IMG] {base}{ext}: {old_sz/1024:.1f}KB -> {new_sz/1024:.1f}KB ({im_main.size[0]}x{im_main.size[1]})")
                else:
                    os.remove(tmp_path)
                    total_after += old_sz

            # Generate 768px mobile variant for large non-logo/non-icon photos & banners
            if not is_logo and not is_icon and im_main.size[0] > 768:
                mob_w = 768
                mob_h = round(im_main.size[1] * (mob_w / im_main.size[0]))
                im_mob = im_main.resize((mob_w, mob_h), Image.Resampling.LANCZOS)
                for fmt, ext, q in [("WEBP", "-mobile.webp", 80), ("AVIF", "-mobile.avif", 60)]:
                    mob_path = os.path.join("app/static/images", base + ext)
                    tmp_mob = mob_path + ".tmp"
                    save_kwargs = {"quality": q}
                    if fmt == "WEBP":
                        save_kwargs["method"] = 6
                    else:
                        save_kwargs["speed"] = 4
                    im_mob.save(tmp_mob, format=fmt, **save_kwargs)
                    os.replace(tmp_mob, mob_path)
                    print(f"[MOB] {base}{ext}: {os.path.getsize(mob_path)/1024:.1f}KB ({mob_w}x{mob_h})")

    print(f"\nIMAGES SUMMARY: {total_before/1024/1024:.2f} MB -> {total_after/1024/1024:.2f} MB")


def optimize_videos():
    jobs = [
        {
            "src": "app/static/video/hero_video_1080p.mp4",
            "dst": "app/static/video/hero_video_1080p.mp4",
            "args": ["-vf", "scale=1920:-2", "-c:v", "libx264", "-crf", "24", "-preset", "slow", "-pix_fmt", "yuv420p", "-g", "48", "-movflags", "+faststart", "-an"],
        },
        {
            "src": "app/static/video/hero_video_720p.mp4",
            "dst": "app/static/video/hero_video_720p.mp4",
            "args": ["-vf", "scale=1280:-2", "-c:v", "libx264", "-crf", "24", "-preset", "slow", "-pix_fmt", "yuv420p", "-g", "48", "-movflags", "+faststart", "-an"],
        },
        {
            "src": "app/static/video/hero_video_mobile.mp4",
            "dst": "app/static/video/hero_video_mobile.mp4",
            "args": ["-vf", "scale=720:-2", "-c:v", "libx264", "-crf", "25", "-preset", "slow", "-pix_fmt", "yuv420p", "-g", "48", "-movflags", "+faststart", "-an"],
        },
        {
            "src": "app/static/video/hero_video_1080p.webm",
            "dst": "app/static/video/hero_video_1080p.webm",
            "args": ["-vf", "scale=1920:-2", "-c:v", "libvpx-vp9", "-crf", "32", "-b:v", "0", "-row-mt", "1", "-deadline", "good", "-cpu-used", "2", "-pix_fmt", "yuv420p", "-an"],
        },
    ]

    for j in jobs:
        src = j["src"]
        dst = j["dst"]
        if not os.path.exists(src):
            continue
        old_mb = os.path.getsize(src) / (1024 * 1024)
        tmp = dst + ".tmp" + os.path.splitext(dst)[1]
        cmd = [FFMPEG, "-y", "-i", src] + j["args"] + [tmp]
        print(f"Encoding {dst}...")
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        if res.returncode == 0 and os.path.exists(tmp) and os.path.getsize(tmp) > 50000:
            new_mb = os.path.getsize(tmp) / (1024 * 1024)
            if new_mb < old_mb:
                os.replace(tmp, dst)
                print(f"[VID] {dst}: {old_mb:.2f} MB -> {new_mb:.2f} MB")
            else:
                os.remove(tmp)
                print(f"[VID] {dst}: kept original ({old_mb:.2f} MB)")
        else:
            if os.path.exists(tmp):
                os.remove(tmp)
            print(f"[ERR] {dst}: {res.stderr[-300:]}")

    # Extract ultra-lightweight crisp poster frame from hero_video_1080p.mp4
    poster_png = "app/static/images/hero_video_poster.tmp.png"
    res = subprocess.run([FFMPEG, "-y", "-i", "app/static/video/hero_video_1080p.mp4", "-vframes", "1", "-q:v", "2", poster_png], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if res.returncode == 0 and os.path.exists(poster_png):
        with Image.open(poster_png) as pimg:
            pimg = pimg.convert("RGB")
            pimg.resize((1280, round(pimg.height * 1280 / pimg.width)), Image.Resampling.LANCZOS).save("app/static/images/hero_video_poster.webp", "WEBP", quality=80, method=6)
            pimg.resize((768, round(pimg.height * 768 / pimg.width)), Image.Resampling.LANCZOS).save("app/static/images/hero_video_poster-mobile.webp", "WEBP", quality=78, method=6)
        os.remove(poster_png)
        print(f"[POSTER] hero_video_poster.webp: {os.path.getsize('app/static/images/hero_video_poster.webp')/1024:.1f}KB")


if __name__ == "__main__":
    optimize_images()
    optimize_videos()


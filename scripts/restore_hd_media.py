import glob
import os
import re
import shutil
import subprocess
from PIL import Image
import imageio_ffmpeg

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

def restore_videos():
    # 1. Lossless faststart remux of original 1080p MP4, 720p MP4, and 1080p WebM from dist/
    for name in ["hero_video_1080p.mp4", "hero_video_720p.mp4"]:
        src = f"dist/static/video/{name}"
        dst = f"app/static/video/{name}"
        if os.path.exists(src):
            tmp = dst + ".tmp.mp4"
            r = subprocess.run([FFMPEG, "-y", "-i", src, "-c", "copy", "-movflags", "+faststart", "-an", tmp], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            if r.returncode == 0 and os.path.exists(tmp):
                os.replace(tmp, dst)
                print(f"[VID-RESTORE] {dst}: {os.path.getsize(dst)/1024/1024:.2f} MB (lossless copy + faststart)")
            else:
                shutil.copy2(src, dst)
                print(f"[VID-COPY] {dst}: {os.path.getsize(dst)/1024/1024:.2f} MB")

    webm_src = "dist/static/video/hero_video_1080p.webm"
    webm_dst = "app/static/video/hero_video_1080p.webm"
    if os.path.exists(webm_src):
        shutil.copy2(webm_src, webm_dst)
        print(f"[VID-RESTORE] {webm_dst}: {os.path.getsize(webm_dst)/1024/1024:.2f} MB (original)")

    # 2. High-definition 720p CRF 19 faststart mobile video from 1080p master (sharp on 3x Retina portrait screens)
    mob_src = "dist/static/video/hero_video_1080p.mp4"
    mob_dst = "app/static/video/hero_video_mobile.mp4"
    if os.path.exists(mob_src):
        tmp = mob_dst + ".tmp.mp4"
        r = subprocess.run([
            FFMPEG, "-y", "-i", mob_src,
            "-vf", "scale=1280:-2",
            "-c:v", "libx264", "-crf", "19", "-preset", "slow",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an", tmp
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if r.returncode == 0 and os.path.exists(tmp):
            os.replace(tmp, mob_dst)
            print(f"[VID-HD-MOBILE] {mob_dst}: {os.path.getsize(mob_dst)/1024/1024:.2f} MB (1280x720 CRF 19 faststart)")

    # 3. Crisp 1920x1080 WebP/AVIF poster frame from original 1080p video
    poster_png = "app/static/images/hero_video_poster.tmp.png"
    r = subprocess.run([FFMPEG, "-y", "-i", "app/static/video/hero_video_1080p.mp4", "-vframes", "1", "-q:v", "1", poster_png], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if r.returncode == 0 and os.path.exists(poster_png):
        with Image.open(poster_png) as pimg:
            pimg = pimg.convert("RGB")
            pimg.save("app/static/images/hero_video_poster.webp", "WEBP", quality=93, method=6)
            pimg.save("app/static/images/hero_video_poster.avif", "AVIF", quality=82, speed=4)
            mob_h = round(pimg.height * (1200 / pimg.width))
            pimg.resize((1200, mob_h), Image.Resampling.LANCZOS).save("app/static/images/hero_video_poster-mobile.webp", "WEBP", quality=91, method=6)
            pimg.resize((1200, mob_h), Image.Resampling.LANCZOS).save("app/static/images/hero_video_poster-mobile.avif", "AVIF", quality=80, speed=4)
        os.remove(poster_png)
        print(f"[POSTER-HD] hero_video_poster.webp: {os.path.getsize('app/static/images/hero_video_poster.webp')/1024:.1f}KB")


def restore_images():
    bases = set()
    for p in glob.glob("app/templates/*.html") + glob.glob("app/static/css/*.css"):
        txt = open(p, encoding="utf-8").read()
        for m in re.findall(r"/static/images/([A-Za-z0-9_./@-]+)\.(?:avif|webp|png|jpg)", txt):
            clean = m.replace("-mobile", "")
            if "favicon" not in clean and "apple-touch-icon" not in clean and "hero_video_poster" not in clean:
                bases.add(clean)

    logo_widths = {
        "website_logo": 900,
        "website_logo_footer": 800,
        "website_logo_footer@1x": 450,
        "khandelia-logo-intro": 1000,
        "NEW_logo": 800,
    }

    for base in sorted(bases):
        # Always prefer original PNG/JPG master (in app/ or dist/)
        src = None
        for root in ("dist/static/images", "app/static/images"):
            for ext in (".png", ".jpg", ".webp"):
                cand = os.path.join(root, base + ext)
                if os.path.exists(cand):
                    src = cand
                    break
            if src:
                break
        if not src:
            continue

        with Image.open(src) as im:
            im = im.convert("RGBA") if im.mode in ("RGBA", "LA", "P") else im.convert("RGB")
            orig_w, orig_h = im.size

            is_logo = base in logo_widths
            is_icon = base.startswith("icons/")
            is_banner = ("banner" in base.lower() or "sunrise" in base.lower() or
                         "rocky-mountains" in base.lower() or "field-processing-facility" in base.lower())

            if is_logo:
                target_w = min(orig_w, logo_widths[base])
                webp_q, avif_q = 95, 86
            elif is_icon:
                target_w = min(orig_w, 260)
                webp_q, avif_q = 92, 84
            elif is_banner:
                target_w = min(orig_w, 2243)
                webp_q, avif_q = 92, 82
            else:
                target_w = min(orig_w, 1620)
                webp_q, avif_q = 92, 82

            if orig_w > target_w:
                im_main = im.resize((target_w, round(orig_h * (target_w / orig_w))), Image.Resampling.LANCZOS)
            else:
                im_main = im

            for fmt, ext, q in [("WEBP", ".webp", webp_q), ("AVIF", ".avif", avif_q)]:
                out_path = os.path.join("app/static/images", base + ext)
                kw = {"quality": q, "method": 6} if fmt == "WEBP" else {"quality": q, "speed": 4}
                im_main.save(out_path, format=fmt, **kw)
                print(f"[IMG-HD] {base}{ext}: {os.path.getsize(out_path)/1024:.1f}KB ({im_main.size[0]}x{im_main.size[1]} q={q})")

            # Crisp 3x Retina Mobile variant (1200px wide, q=91 WebP / q=80 AVIF)
            if not is_logo and not is_icon:
                mob_w = min(im_main.size[0], 1200)
                mob_h = round(im_main.size[1] * (mob_w / im_main.size[0]))
                im_mob = im_main.resize((mob_w, mob_h), Image.Resampling.LANCZOS) if mob_w < im_main.size[0] else im_main
                for fmt, ext, q in [("WEBP", "-mobile.webp", 91), ("AVIF", "-mobile.avif", 80)]:
                    mob_path = os.path.join("app/static/images", base + ext)
                    kw = {"quality": q, "method": 6} if fmt == "WEBP" else {"quality": q, "speed": 4}
                    im_mob.save(mob_path, format=fmt, **kw)
                    print(f"[MOB-HD] {base}{ext}: {os.path.getsize(mob_path)/1024:.1f}KB ({mob_w}x{mob_h} q={q})")


if __name__ == "__main__":
    restore_videos()
    restore_images()


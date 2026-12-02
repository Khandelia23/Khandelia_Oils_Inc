import os
import subprocess
import imageio_ffmpeg

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

jobs = [
    ("app/static/video/hero_video_1080p.mp4", ["-vf", "scale=1920:-2", "-r", "24", "-c:v", "libx264", "-crf", "27", "-preset", "slow", "-pix_fmt", "yuv420p", "-g", "48", "-movflags", "+faststart", "-an"]),
    ("app/static/video/hero_video_720p.mp4", ["-vf", "scale=1280:-2", "-r", "24", "-c:v", "libx264", "-crf", "27", "-preset", "slow", "-pix_fmt", "yuv420p", "-g", "48", "-movflags", "+faststart", "-an"]),
    ("app/static/video/hero_video_mobile.mp4", ["-vf", "scale=720:-2", "-r", "24", "-c:v", "libx264", "-crf", "28", "-preset", "slow", "-pix_fmt", "yuv420p", "-g", "48", "-movflags", "+faststart", "-an"]),
    ("app/static/video/hero_video_1080p.webm", ["-vf", "scale=1920:-2", "-r", "24", "-c:v", "libvpx-vp9", "-crf", "35", "-b:v", "0", "-row-mt", "1", "-deadline", "good", "-cpu-used", "2", "-pix_fmt", "yuv420p", "-an"]),
]

for dst, args in jobs:
    old_mb = os.path.getsize(dst) / (1024 * 1024)
    tmp = dst + ".tmp" + os.path.splitext(dst)[1]
    res = subprocess.run([FFMPEG, "-y", "-i", dst] + args + [tmp], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode == 0 and os.path.exists(tmp) and os.path.getsize(tmp) > 50000:
        new_mb = os.path.getsize(tmp) / (1024 * 1024)
        if new_mb < old_mb:
            os.replace(tmp, dst)
            print(f"[VID] {dst}: {old_mb:.2f} MB -> {new_mb:.2f} MB")
        else:
            os.remove(tmp)
            print(f"[VID] {dst}: kept {old_mb:.2f} MB")
    else:
        if os.path.exists(tmp):
            os.remove(tmp)
        print(f"[ERR] {dst}: {res.stderr[-250:]}")


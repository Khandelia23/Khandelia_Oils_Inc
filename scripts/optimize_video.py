import os
import subprocess
import imageio_ffmpeg
from PIL import Image

ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
input_video = "video/khandelia-canola-oil-from-seed-to-oil-alberta-canada.mp4"

output_dir = "app/static/video"
os.makedirs(output_dir, exist_ok=True)
images_dir = "app/static/images"
os.makedirs(images_dir, exist_ok=True)

# 1. Extract high-quality poster frame at 1.5s
poster_jpg = os.path.join(images_dir, "hero_video_poster.jpg")
poster_webp = os.path.join(images_dir, "hero_video_poster.webp")

cmd_poster = [
    ffmpeg_exe, "-y",
    "-ss", "1.5",
    "-i", input_video,
    "-vframes", "1",
    "-q:v", "2",
    "-vf", "scale=1920:1080",
    poster_jpg
]
print("Extracting poster frame...")
subprocess.run(cmd_poster, check=True)

# Convert poster to WebP as well
with Image.open(poster_jpg) as im:
    im.save(poster_webp, "WEBP", quality=90)
print(f"Saved poster frame to {poster_jpg} and {poster_webp}")

# 2. Generate 1080p MP4 (H.264, muted/no audio, faststart, crf 24)
out_1080_mp4 = os.path.join(output_dir, "hero_video_1080p.mp4")
cmd_1080_mp4 = [
    ffmpeg_exe, "-y",
    "-i", input_video,
    "-vf", "scale=1920:1080",
    "-c:v", "libx264",
    "-profile:v", "high",
    "-level", "4.1",
    "-preset", "medium",
    "-crf", "24",
    "-an",  # Strip audio for background video to save bandwidth
    "-movflags", "+faststart",  # Enable progressive streaming
    out_1080_mp4
]
print("Encoding 1080p MP4 (faststart, no audio)...")
subprocess.run(cmd_1080_mp4, check=True)
size_1080 = os.path.getsize(out_1080_mp4) / (1024 * 1024)
print(f"Saved {out_1080_mp4} ({size_1080:.2f} MB)")

# 3. Generate 720p MP4 (H.264, optimized for mobile/tablet, crf 26)
out_720_mp4 = os.path.join(output_dir, "hero_video_720p.mp4")
cmd_720_mp4 = [
    ffmpeg_exe, "-y",
    "-i", input_video,
    "-vf", "scale=1280:720",
    "-c:v", "libx264",
    "-profile:v", "main",
    "-preset", "medium",
    "-crf", "26",
    "-an",
    "-movflags", "+faststart",
    out_720_mp4
]
print("Encoding 720p MP4...")
subprocess.run(cmd_720_mp4, check=True)
size_720 = os.path.getsize(out_720_mp4) / (1024 * 1024)
print(f"Saved {out_720_mp4} ({size_720:.2f} MB)")

# 4. Generate WebM 1080p (VP9) for modern browsers
out_1080_webm = os.path.join(output_dir, "hero_video_1080p.webm")
cmd_1080_webm = [
    ffmpeg_exe, "-y",
    "-i", input_video,
    "-vf", "scale=1920:1080",
    "-c:v", "libvpx-vp9",
    "-b:v", "0",
    "-crf", "32",
    "-an",
    out_1080_webm
]
print("Encoding 1080p WebM (VP9)...")
subprocess.run(cmd_1080_webm, check=True)
size_webm = os.path.getsize(out_1080_webm) / (1024 * 1024)
print(f"Saved {out_1080_webm} ({size_webm:.2f} MB)")

print("All video optimization tasks completed successfully.")


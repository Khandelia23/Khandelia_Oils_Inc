import subprocess
import imageio_ffmpeg
import json

ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
print(f"FFmpeg binary: {ffmpeg_exe}")

video_path = "video/khandelia-canola-oil-from-seed-to-oil-alberta-canada.mp4"

# Run ffprobe / ffmpeg -i to inspect video
cmd = [ffmpeg_exe, "-i", video_path]
res = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
print("=== VIDEO INFO ===")
for line in res.stderr.splitlines():
    if any(k in line for k in ["Duration:", "Stream #", "Video:", "Audio:", "fps"]):
        print(line.strip())


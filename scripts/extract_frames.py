import subprocess
import imageio_ffmpeg
import os

ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
video_path = "video/khandelia-canola-oil-from-seed-to-oil-alberta-canada.mp4"
os.makedirs("app/static/video_frames", exist_ok=True)

# Extract frames at intervals
for sec in [1, 5, 10, 15, 20, 25]:
    out_img = f"app/static/video_frames/frame_{sec:02d}s.jpg"
    cmd = [
        ffmpeg_exe, "-y",
        "-ss", str(sec),
        "-i", video_path,
        "-vframes", "1",
        "-q:v", "2",
        "-vf", "scale=1280:-1",
        out_img
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"Extracted {out_img}")

print("Frames extracted.")


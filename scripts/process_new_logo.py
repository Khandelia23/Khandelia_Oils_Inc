"""
Process the new user logo (NEW_logo.png):
1. Copy raw file to app/static/images/NEW_logo_raw.png
2. Floodfill background from all 4 borders to remove off-white background with zero inner leakage.
3. Apply high-precision antialiasing.
4. Crop tightly with balanced padding.
5. Export WebP, PNG, and transparent variants.
"""

import os
from collections import deque
from PIL import Image, ImageFilter
import numpy as np

SRC = r"D:\Ryaan Sir Website\Logos\NEW_logo.png"
STATIC_IMG = r"app/static/images"

def main():
    os.makedirs(STATIC_IMG, exist_ok=True)
    
    # 1. Load original
    im_orig = Image.open(SRC).convert("RGB")
    im_orig.save(os.path.join(STATIC_IMG, "NEW_logo_original.png"))
    im_orig.save(os.path.join(STATIC_IMG, "logo_original.png"))
    
    arr = np.array(im_orig)
    h, w, _ = arr.shape
    
    # 2. Floodfill background from outer edges
    # Top-left corner is ~ [254, 253, 253]
    bg_ref = np.array([254, 253, 253], dtype=np.int16)
    diff = np.abs(arr.astype(np.int16) - bg_ref).sum(axis=-1)
    
    visited = np.zeros((h, w), dtype=bool)
    q = deque()
    threshold = 32
    
    for x in range(w):
        for y in [0, h - 1]:
            if diff[y, x] < threshold and not visited[y, x]:
                visited[y, x] = True
                q.append((y, x))
    for y in range(h):
        for x in [0, w - 1]:
            if diff[y, x] < threshold and not visited[y, x]:
                visited[y, x] = True
                q.append((y, x))
                
    while q:
        cy, cx = q.popleft()
        for dy, dx in ((-1,0), (1,0), (0,-1), (0,1)):
            ny, nx = cy + dy, cx + dx
            if 0 <= ny < h and 0 <= nx < w and not visited[ny, nx]:
                if diff[ny, nx] < threshold:
                    visited[ny, nx] = True
                    q.append((ny, nx))
                    
    # Artwork mask
    artwork = ~visited
    y_idx, x_idx = np.where(artwork)
    pad = 12
    y0 = max(0, y_idx.min() - pad)
    y1 = min(h, y_idx.max() + pad)
    x0 = max(0, x_idx.min() - pad)
    x1 = min(w, x_idx.max() + pad)
    
    cropped_arr = arr[y0:y1, x0:x1]
    cropped_visited = visited[y0:y1, x0:x1]
    ch, cw, _ = cropped_arr.shape
    
    # Antialiased alpha mask
    mask_img = Image.fromarray((~cropped_visited).astype(np.uint8) * 255, mode="L")
    blur_mask = mask_img.filter(ImageFilter.GaussianBlur(radius=0.7))
    
    rgba = np.zeros((ch, cw, 4), dtype=np.uint8)
    rgba[:, :, :3] = cropped_arr
    rgba[:, :, 3] = np.array(blur_mask)
    
    result = Image.fromarray(rgba, mode="RGBA")
    
    # Save standard outputs
    outputs = [
        ("NEW_logo.png", "PNG", {}),
        ("NEW_logo.webp", "WEBP", {"quality": 95}),
        ("logo_transparent.png", "PNG", {}),
        ("logo_transparent.webp", "WEBP", {"quality": 95}),
        ("logo.png", "PNG", {}),
        ("logo.webp", "WEBP", {"quality": 95}),
    ]
    
    for filename, fmt, kwargs in outputs:
        dest = os.path.join(STATIC_IMG, filename)
        result.save(dest, fmt, **kwargs)
        print(f"Saved: {dest} ({os.path.getsize(dest):,} bytes)")
        
    # Also create favicon 64x64 and 32x32
    fav = result.copy()
    # Make square by padding
    max_side = max(fav.width, fav.height)
    square_fav = Image.new("RGBA", (max_side, max_side), (0, 0, 0, 0))
    square_fav.paste(fav, ((max_side - fav.width) // 2, (max_side - fav.height) // 2))
    fav_64 = square_fav.resize((64, 64), Image.Resampling.LANCZOS)
    fav_64.save(os.path.join(STATIC_IMG, "favicon.png"))
    fav_32 = square_fav.resize((32, 32), Image.Resampling.LANCZOS)
    fav_32.save(os.path.join("app/static", "favicon.ico"), format="ICO")
    print("Favicons generated successfully!")

if __name__ == "__main__":
    main()


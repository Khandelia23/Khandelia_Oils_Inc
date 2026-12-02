"""
Process custom logos:
1. Floodfill outer white background from image edges.
2. Generate antialiased alpha transparency.
3. Crop tightly to the circular emblem bounding box (maximizing visible size).
4. Save as high-performance RGBA WebP, AVIF, PNG, and exact cream-matched (#F5F2E8) fallback.
"""

import os
from collections import deque
from PIL import Image, ImageFilter
import numpy as np

SRC_DIR = r"D:\Ryaan Sir Website\Logos"
DST_DIR = r"app/static/images/icons"
CREAM_RGB = (245, 242, 232) # #F5F2E8

os.makedirs(DST_DIR, exist_ok=True)

FILES = [
    "canadian-grown-canola-agriculture.png",
    "mechanical-canola-expeller-pressing.png",
    "canola-oil-product-quality.png",
    "alberta-canola-processing-facility.png",
    "canola-processing-facility-under-development.png"
]

def extract_outer_mask(arr, threshold=242):
    h, w, _ = arr.shape
    visited = np.zeros((h, w), dtype=bool)
    q = deque()
    
    # Check borders for outer background
    for x in range(w):
        for y in [0, h - 1]:
            if np.all(arr[y, x] >= threshold):
                q.append((y, x))
                visited[y, x] = True
    for y in range(h):
        for x in [0, w - 1]:
            if not visited[y, x] and np.all(arr[y, x] >= threshold):
                q.append((y, x))
                visited[y, x] = True
                
    while q:
        cy, cx = q.popleft()
        for dy, dx in [(-1,0), (1,0), (0,-1), (0,1)]:
            ny, nx = cy + dy, cx + dx
            if 0 <= ny < h and 0 <= nx < w and not visited[ny, nx]:
                if np.all(arr[ny, nx] >= threshold):
                    visited[ny, nx] = True
                    q.append((ny, nx))
    return visited

def process_all_logos():
    for f in FILES:
        src_path = os.path.join(SRC_DIR, f)
        base = os.path.splitext(f)[0]
        
        im = Image.open(src_path).convert("RGB")
        arr = np.array(im)
        h, w, _ = arr.shape
        
        # 1. Identify outer background
        outer_mask = extract_outer_mask(arr, threshold=242)
        
        # 2. Find bounding box of artwork (where outer_mask is False)
        artwork_mask = ~outer_mask
        y_idx, x_idx = np.where(artwork_mask)
        
        pad = 6
        x0 = max(0, x_idx.min() - pad)
        x1 = min(w, x_idx.max() + pad)
        y0 = max(0, y_idx.min() - pad)
        y1 = min(h, y_idx.max() + pad)
        
        # Ensure square bounding box for circular emblem
        box_w = x1 - x0
        box_h = y1 - y0
        side = max(box_w, box_h)
        cx = (x0 + x1) // 2
        cy = (y0 + y1) // 2
        
        x0 = max(0, cx - side // 2)
        x1 = min(w, x0 + side)
        y0 = max(0, cy - side // 2)
        y1 = min(h, y0 + side)
        
        # 3. Create Alpha Channel
        # Alpha is 0 for outer background, 255 for artwork
        alpha = np.full((h, w), 255, dtype=np.uint8)
        alpha[outer_mask] = 0
        
        # Create RGBA image
        rgba_arr = np.dstack([arr, alpha])
        rgba_im = Image.fromarray(rgba_arr, mode="RGBA")
        
        # Crop tightly to emblem
        cropped_rgba = rgba_im.crop((x0, y0, x1, y1))
        
        # Resize to crisp 256x256 retina size
        target_size = (256, 256)
        final_rgba = cropped_rgba.resize(target_size, Image.Resampling.LANCZOS)
        
        # Create cream-backed version matching #F5F2E8
        cream_bg = Image.new("RGBA", target_size, CREAM_RGB + (255,))
        cream_composite = Image.alpha_composite(cream_bg, final_rgba).convert("RGB")
        
        # 4. Save formats in app/static/images/icons
        # A) Transparent WebP
        webp_path = os.path.join(DST_DIR, f"{base}.webp")
        final_rgba.save(webp_path, format="WEBP", quality=92, method=6)
        
        # B) Transparent AVIF
        avif_path = os.path.join(DST_DIR, f"{base}.avif")
        final_rgba.save(avif_path, format="AVIF", quality=85)
        
        # C) Transparent PNG
        png_path = os.path.join(DST_DIR, f"{base}.png")
        final_rgba.save(png_path, format="PNG", optimize=True)
        
        # D) Cream-backed fallback JPEG
        jpg_path = os.path.join(DST_DIR, f"{base}.jpg")
        cream_composite.save(jpg_path, format="JPEG", quality=90, progressive=True)
        
        print(f"Processed {base}: {target_size}, transparent RGBA + cream-matched fallback saved.")

if __name__ == "__main__":
    process_all_logos()


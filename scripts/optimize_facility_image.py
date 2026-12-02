"""
Image Optimization Pipeline for Khandelia Oils Inc. — Conceptual Facility
Converts original source PNG into high-performance next-gen formats (AVIF, WebP, Progressive JPEG)
with 1x standard and 2x retina resolutions, metadata stripping, and perceptual quality tuning.
"""

import os
from PIL import Image

SOURCE_PATH = r"D:\Ryaan Sir Website\Images _use _for_websites\Khandelia Oils Inc. – Conceptual Facility.png"
OUTPUT_DIR = "app/static/images"

def optimize_facility_asset():
    if not os.path.exists(SOURCE_PATH):
        raise FileNotFoundError(f"Source file not found: {SOURCE_PATH}")
    
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    with Image.open(SOURCE_PATH) as im:
        im = im.convert("RGB")
        orig_w, orig_h = im.size
        orig_size = os.path.getsize(SOURCE_PATH)
        print(f"Loaded source image: {orig_w}x{orig_h}, {orig_size:,} bytes")
        
        # Dimensions
        # 1x target: 920px width (matches maximum half-grid width on desktop + full mobile)
        w_1x = 920
        h_1x = int(round(w_1x * orig_h / orig_w))
        im_1x = im.resize((w_1x, h_1x), Image.Resampling.LANCZOS)
        
        # 2x target: 1840px width (retina / high-DPI displays)
        w_2x = 1840
        h_2x = int(round(w_2x * orig_h / orig_w))
        im_2x = im.resize((w_2x, h_2x), Image.Resampling.LANCZOS)
        
        # 1. AVIF Format (Highest compression efficiency, next-gen)
        im_1x.save(os.path.join(OUTPUT_DIR, "facility_concept.avif"), format="AVIF", quality=82)
        im_2x.save(os.path.join(OUTPUT_DIR, "facility_concept@2x.avif"), format="AVIF", quality=80)
        
        # 2. WebP Format (Universal modern browser support)
        im_1x.save(os.path.join(OUTPUT_DIR, "facility_concept.webp"), format="WEBP", quality=85, method=6)
        im_2x.save(os.path.join(OUTPUT_DIR, "facility_concept@2x.webp"), format="WEBP", quality=85, method=6)
        
        # 3. Progressive JPEG Fallback
        im_1x.save(os.path.join(OUTPUT_DIR, "facility_concept.jpg"), format="JPEG", quality=85, progressive=True, optimize=True)
        im_2x.save(os.path.join(OUTPUT_DIR, "facility_concept@2x.jpg"), format="JPEG", quality=85, progressive=True, optimize=True)
        
    print("\n--- Optimization Summary ---")
    print(f"Original Raw PNG: {orig_size:>10,} bytes (100.0%)")
    for fname in [
        "facility_concept.avif",
        "facility_concept@2x.avif",
        "facility_concept.webp",
        "facility_concept@2x.webp",
        "facility_concept.jpg",
        "facility_concept@2x.jpg"
    ]:
        p = os.path.join(OUTPUT_DIR, fname)
        size = os.path.getsize(p)
        pct = (size / orig_size) * 100
        reduction = 100 - pct
        speedup = orig_size / size
        print(f"{fname:<28}: {size:>10,} bytes ({pct:5.1f}% of orig | -{reduction:5.1f}% | {speedup:4.1f}x smaller)")

if __name__ == "__main__":
    optimize_facility_asset()


import urllib.request
import os
from PIL import Image
import io

os.makedirs("app/static/images", exist_ok=True)

# Curated high-resolution authentic agricultural & industrial photography (Unsplash license: free commercial use)
PHOTOS = {
    # 1. Vibrant panoramic canola field with prairie sky
    "hero_canola_field": "https://images.unsplash.com/photo-1500382017468-9049fed747ef?w=1920&auto=format&fit=crop&q=85",
    
    # 2. Golden canola blooms in Alberta / prairie
    "canola_prairie_bloom": "https://images.unsplash.com/photo-1530595467537-0b5996c41f2d?w=1600&auto=format&fit=crop&q=85",
    
    # 3. Golden oil pouring / culinary purity
    "canola_oil_pure": "https://images.unsplash.com/photo-1474979266404-7eaacbcd87c5?w=1200&auto=format&fit=crop&q=85",
    
    # 4. Agricultural seeds / grains macro
    "canola_seeds_macro": "https://images.unsplash.com/photo-1574943320219-553eb213f72d?w=1200&auto=format&fit=crop&q=85",
    
    # 5. Modern grain silos and industrial agricultural facility
    "grain_silos_facility": "https://images.unsplash.com/photo-1595878715977-2e8f8df18ea8?w=1400&auto=format&fit=crop&q=85",
}

for name, url in PHOTOS.items():
    print(f"Fetching {name}...")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=12) as response:
            data = response.read()
            im = Image.open(io.BytesIO(data)).convert("RGB")
            
            # Save WebP and JPG
            webp_path = f"app/static/images/{name}.webp"
            jpg_path = f"app/static/images/{name}.jpg"
            im.save(webp_path, "WEBP", quality=88)
            im.save(jpg_path, "JPEG", quality=88)
            print(f"  Saved {webp_path} ({im.size})")
    except Exception as e:
        print(f"  Error fetching {name}: {e}")

print("Photo curation completed.")


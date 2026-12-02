from PIL import Image
import numpy as np

# Let's inspect the 5 page mockup images
# Let's see what visual components exist on each:
# Page 4: Home
# Page 5: About Us
# Page 6: Our Process
# Page 7: Our Journey
# Page 8: Contact

pages = {
    "Home": "extracted_images/p4_img1_17.png",
    "About": "extracted_images/p5_img1_20.png",
    "Process": "extracted_images/p6_img1_23.png",
    "Journey": "extracted_images/p7_img1_26.png",
    "Contact": "extracted_images/p8_img1_29.png"
}

for name, path in pages.items():
    im = Image.open(path)
    print(f"\n=== {name} ({im.size}) ===")
    # Let's crop into 4 quadrants or horizontal bands to see average brightness and color
    w, h = im.size
    for i in range(4):
        band = im.crop((0, int(i*h/4), w, int((i+1)*h/4)))
        arr = np.array(band)
        print(f"  Band {i+1} (y={int(i*h/4)}..{int((i+1)*h/4)}): mean RGB = {arr.mean(axis=(0,1)).astype(int)}")


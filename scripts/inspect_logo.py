import fitz
from PIL import Image
import os

doc = fitz.open("Khandelia oil website rough draft  (1).pdf")
for page_num in range(len(doc)):
    page = doc[page_num]
    drawings = page.get_drawings()
    images = page.get_images()
    print(f"Page {page_num+1}: {len(drawings)} drawing paths, {len(images)} images")

# Check logo_final.png details
with Image.open("logo_final.png") as img:
    print(f"logo_final.png size: {img.size}, mode: {img.mode}, info: {img.info}")


import fitz # PyMuPDF
import os

pdf_path = "Khandelia oil website rough draft  (1).pdf"
doc = fitz.open(pdf_path)
print(f"Total pages: {len(doc)}")

os.makedirs("extracted_content", exist_ok=True)
os.makedirs("extracted_images", exist_ok=True)

for i, page in enumerate(doc):
    text = page.get_text("text")
    with open(f"extracted_content/page_{i+1}.txt", "w", encoding="utf-8") as f:
        f.write(text)
    preview = text[:200].replace("\n", " ") if text else "[NO TEXT]"
    print(f"--- PAGE {i+1} --- ({len(text)} chars)")
    print(f"  Preview: {preview}")
    
    # Extract images
    image_list = page.get_images(full=True)
    print(f"  Page {i+1} has {len(image_list)} images")
    for img_idx, img in enumerate(image_list):
        xref = img[0]
        try:
            base_image = doc.extract_image(xref)
            image_bytes = base_image["image"]
            image_ext = base_image["ext"]
            w = base_image["width"]
            h = base_image["height"]
            img_filename = f"extracted_images/p{i+1}_img{img_idx+1}_{xref}.{image_ext}"
            with open(img_filename, "wb") as f_img:
                f_img.write(image_bytes)
            print(f"    Saved {img_filename} ({w}x{h}, {image_ext})")
        except Exception as e:
            print(f"    Failed to extract image {xref}: {e}")


import fitz
from PIL import Image
import numpy as np

# Let's inspect logo_final.png
img = Image.open("logo_final.png")
print("logo_final.png size:", img.size)

# Let's see what each page 4-13 image shows.
# Let's print out what text is on the PDF pages 4-13
doc = fitz.open("Khandelia oil website rough draft  (1).pdf")
for i in range(3, len(doc)):
    page = doc[i]
    print(f"=== PAGE {i+1} ===")
    print(page.get_text())

from PIL import Image
import numpy as np

im2 = Image.open(r"C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29\.user_uploaded\media_1794655060212_2bf8dfdf.png")
w, h = im2.size
print(f"Image 2 dimensions: {w}x{h}")

# Background color sample
# Sample near top-left, bottom-left, top-right
arr = np.array(im2.convert("RGB"))
bg_sample = arr[50, 20]
print(f"Background RGB: {bg_sample} -> #{bg_sample[0]:02x}{bg_sample[1]:02x}{bg_sample[2]:02x}")

# Let's crop into the 4 items
# Item 1: x: 40 to 280
# Item 2: x: 280 to 520
# Item 3: x: 520 to 740
# Item 4: x: 740 to 980
im2.crop((30, 10, 275, 120)).save("screenshots/ref_item1.png")
im2.crop((275, 10, 510, 120)).save("screenshots/ref_item2.png")
im2.crop((510, 10, 735, 120)).save("screenshots/ref_item3.png")
im2.crop((735, 10, 990, 120)).save("screenshots/ref_item4.png")

print("Reference item crops saved.")


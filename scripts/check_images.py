import os
from PIL import Image

for i in range(4, 14):
    for f in sorted(os.listdir('extracted_images')):
        if f.startswith(f'p{i}_'):
            path = os.path.join('extracted_images', f)
            im = Image.open(path)
            print(f"Page {i}: {f}, size={im.size}, format={im.format}")


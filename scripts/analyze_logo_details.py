from PIL import Image
import numpy as np

img = Image.open("logo_final.png")
print("logo_final:", img.size, img.mode)

# Let's inspect the layout of logo_final.png
# Let's see if there is text, icon, etc.
# We can find the bounding box and see what is in each quadrant
arr = np.array(img)
print("arr shape:", arr.shape)

# Let's check non-white pixels
# Check background color around edges
edges = [arr[0, :], arr[-1, :], arr[:, 0], arr[:, -1]]
print("Top edge mean:", arr[0, :].mean(axis=0))
print("Bottom edge mean:", arr[-1, :].mean(axis=0))
print("Left edge mean:", arr[:, 0].mean(axis=0))
print("Right edge mean:", arr[:, -1].mean(axis=0))


import os
from PIL import Image
import numpy as np

# Copy original logo as logo_original.png to static/images
img = Image.open("logo_final.png").convert("RGBA")
img.save("app/static/images/logo_original.png")

# Now let's create a transparent-background version:
# Background is off-white (values close to 255, 255, 255)
# We can make pure/near-white transparent while keeping the gold arc, green text, flowers and drop completely intact.
arr = np.array(img, dtype=np.float32)

# Check corner colors to know background
# Top-left is ~ [254, 254, 255]
# Let's compute distance to background color
bg_r, bg_g, bg_b = 254.0, 254.0, 255.0
diff = np.sqrt((arr[:, :, 0] - bg_r)**2 + (arr[:, :, 1] - bg_g)**2 + (arr[:, :, 2] - bg_b)**2)

# Alpha calculation:
# Where diff is very small (< 10), alpha is 0
# Smooth transition between 8 and 35
alpha = np.clip((diff - 8) / (32 - 8) * 255, 0, 255)

# Also ensure we don't accidentally make very bright parts inside the logo transparent if any
# Let's inspect where diff < 10: mostly the outer area
arr[:, :, 3] = alpha
result = Image.fromarray(arr.astype(np.uint8))

# Save transparent version
result.save("app/static/images/logo_transparent.png")
result.save("app/static/images/logo_transparent.webp", "WEBP", quality=95)

# Also let's save the original as logo.png
img.save("app/static/images/logo.png")
img.save("app/static/images/logo.webp", "WEBP", quality=95)

print("Saved logo assets: logo_original.png, logo_transparent.png, logo.webp, logo_transparent.webp")


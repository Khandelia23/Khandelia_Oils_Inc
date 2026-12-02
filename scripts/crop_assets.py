import os
from PIL import Image

os.makedirs("app/static/images", exist_ok=True)

# 1. Facility rendering from p4 (x: 0..850, y: 620..950 roughly)
p4 = Image.open("extracted_images/p4_img1_17.png")
w, h = p4.size

# Let's inspect coordinates in p4 for facility
# In p4, lower left has the facility rendering
facility_crop = p4.crop((0, int(h * 0.61), int(w * 0.55), int(h * 0.96)))
facility_crop.save("app/static/images/facility_concept.webp", "WEBP", quality=95)
facility_crop.save("app/static/images/facility_concept.jpg", "JPEG", quality=95)
print("Saved facility_concept.webp / jpg", facility_crop.size)

# 2. Hero background from p4 (mountain & canola fields)
hero_crop = p4.crop((0, int(h * 0.10), w, int(h * 0.49)))
hero_crop.save("app/static/images/hero_canola_field.webp", "WEBP", quality=95)
hero_crop.save("app/static/images/hero_canola_field.jpg", "JPEG", quality=95)
print("Saved hero_canola_field.webp / jpg", hero_crop.size)

# 3. Process crops from p6
p6 = Image.open("extracted_images/p6_img1_23.png")
pw, ph = p6.size

# Seeds mound from hero
seeds_hero = p6.crop((int(pw * 0.50), int(ph * 0.18), int(pw * 0.98), int(ph * 0.32)))
seeds_hero.save("app/static/images/canola_seeds_bloom.webp", "WEBP", quality=95)

# Step 1: Seed cleaning
step1 = p6.crop((int(pw * 0.048), int(ph * 0.54), int(pw * 0.20), int(ph * 0.64)))
step1.save("app/static/images/process_step1_reception.webp", "WEBP", quality=95)

# Step 2: Conditioning
step2 = p6.crop((int(pw * 0.245), int(ph * 0.54), int(pw * 0.395), int(ph * 0.64)))
step2.save("app/static/images/process_step2_conditioning.webp", "WEBP", quality=95)

# Step 3: Expeller Pressing
step3 = p6.crop((int(pw * 0.435), int(ph * 0.54), int(pw * 0.585), int(ph * 0.64)))
step3.save("app/static/images/process_step3_expeller.webp", "WEBP", quality=95)

# Step 4: Filtration
step4 = p6.crop((int(pw * 0.625), int(ph * 0.54), int(pw * 0.775), int(ph * 0.64)))
step4.save("app/static/images/process_step4_filtration.webp", "WEBP", quality=95)

# Step 5: Canola Meal
step5 = p6.crop((int(pw * 0.815), int(ph * 0.54), int(pw * 0.965), int(ph * 0.64)))
step5.save("app/static/images/process_step5_meal.webp", "WEBP", quality=95)

# Oil bowl product
oil_product = p6.crop((int(pw * 0.238), int(ph * 0.835), int(pw * 0.334), int(ph * 0.96)))
oil_product.save("app/static/images/product_canola_oil.webp", "WEBP", quality=95)

# Meal product
meal_product = p6.crop((int(pw * 0.485), int(ph * 0.835), int(pw * 0.58), int(ph * 0.96)))
meal_product.save("app/static/images/product_canola_meal.webp", "WEBP", quality=95)

# Canola oil bowl from p5
p5 = Image.open("extracted_images/p5_img1_20.png")
oil_bowl = p5.crop((int(p5.width * 0.74), int(p5.height * 0.38), int(p5.width * 0.975), int(p5.height * 0.72)))
oil_bowl.save("app/static/images/about_oil_pour.webp", "WEBP", quality=95)

# Canola close-up from p7
p7 = Image.open("extracted_images/p7_img1_26.png")
canola_closeup = p7.crop((int(p7.width * 0.66), int(p7.height * 0.315), int(p7.width * 0.97), int(p7.height * 0.455)))
canola_closeup.save("app/static/images/canola_flower_detail.webp", "WEBP", quality=95)

print("All asset crops saved successfully.")


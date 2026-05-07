"""
Generates synthetic test images in images/ for quick demo purposes.
Run once: python generate_test_images.py
"""
import cv2
import numpy as np
import os

OUT = "images"
os.makedirs(OUT, exist_ok=True)

SIZE = (400, 400)

# 1. Sharp / good image
sharp = np.zeros((*SIZE, 3), dtype=np.uint8)
for i in range(0, 400, 40):
    cv2.line(sharp, (i, 0), (i, 400), (200, 200, 200), 1)
    cv2.line(sharp, (0, i), (400, i), (200, 200, 200), 1)
cv2.rectangle(sharp, (50, 50), (350, 350), (100, 180, 255), 3)
cv2.circle(sharp, (200, 200), 80, (255, 100, 50), -1)
cv2.putText(sharp, "SHARP", (130, 210), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 2)
cv2.imwrite(f"{OUT}/good_sharp.jpg", sharp)

# 2. Blurry image
blurry = cv2.GaussianBlur(sharp, (31, 31), 0)
cv2.imwrite(f"{OUT}/bad_blurry.jpg", blurry)

# 3. Dark image
dark = (sharp * 0.15).astype(np.uint8)
cv2.imwrite(f"{OUT}/bad_dark.jpg", dark)

# 4. Overexposed image
bright = np.clip(sharp.astype(np.int32) + 120, 0, 255).astype(np.uint8)
cv2.imwrite(f"{OUT}/bad_bright.jpg", bright)

# 5. Noisy image
noise = np.random.randint(0, 80, sharp.shape, dtype=np.uint8)
noisy = np.clip(sharp.astype(np.int32) + noise - 40, 0, 255).astype(np.uint8)
cv2.imwrite(f"{OUT}/bad_noisy.jpg", noisy)

# 6. Low contrast image
low_contrast = np.full((*SIZE, 3), 128, dtype=np.uint8)
cv2.putText(low_contrast, "LOW CONTRAST", (40, 210), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (140, 140, 140), 2)
cv2.imwrite(f"{OUT}/bad_low_contrast.jpg", low_contrast)

print("Test images written to images/")

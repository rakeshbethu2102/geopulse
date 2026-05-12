# GeoPulse - Main Application File
import cv2
import os
import matplotlib.pyplot as plt

from modules.preprocess import preprocess_image
from modules.ridge_detection import compute_ridge_energy
from modules.contour_tracker import trace_bottom_contour
from modules.discontinuity_handler import smooth_contour
from modules.denoise import denoise_between_contours
from modules.visualization import draw_contour
from modules.utils import ensure_output_folder


INPUT_IMAGE = "data/input/test.png"
OUTPUT_FOLDER = "data/output"


ensure_output_folder(OUTPUT_FOLDER)


# STEP 1 — PREPROCESS
original, enhanced = preprocess_image(INPUT_IMAGE)
# STEP 2 — RIDGE DETECTION
energy_map = compute_ridge_energy(enhanced)


# STEP 3 — TRACE CONTOUR
contour = trace_bottom_contour(energy_map)


# STEP 4 — HANDLE DISCONTINUITIES
smooth = smooth_contour(contour)


# STEP 5 — DENOISE REGION
denoised = denoise_between_contours(original, smooth)


# STEP 6 — DRAW CONTOUR
final_output = draw_contour(denoised, smooth)


# SAVE OUTPUTS
cv2.imwrite(f"{OUTPUT_FOLDER}/enhanced.png", enhanced)
cv2.imwrite(f"{OUTPUT_FOLDER}/energy_map.png", energy_map)
cv2.imwrite(f"{OUTPUT_FOLDER}/denoised.png", denoised)
cv2.imwrite(f"{OUTPUT_FOLDER}/final_output.png", final_output)


print("Processing Completed")
print("Results saved in data/output")


# DISPLAY RESULTS
plt.figure(figsize=(14, 8))

plt.subplot(2, 2, 1)
plt.imshow(original, cmap='gray')
plt.title("Original")
plt.axis('off')

plt.subplot(2, 2, 2)
plt.imshow(energy_map, cmap='gray')
plt.title("Energy Map")
plt.axis('off')

plt.subplot(2, 2, 3)
plt.imshow(denoised, cmap='gray')
plt.title("Denoised")
plt.axis('off')

plt.subplot(2, 2, 4)
plt.imshow(cv2.cvtColor(final_output, cv2.COLOR_BGR2RGB))
plt.title("Final Contour")
plt.axis('off')

plt.tight_layout()
plt.show()
# Preprocessing module
import cv2
import numpy as np


def preprocess_image(image_path):

    image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

    if image is None:
        raise ValueError("Image not found")

    # Gaussian blur removes grain noise
    blurred = cv2.GaussianBlur(image, (5, 5), 0)

    # CLAHE improves weak contours
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    enhanced = clahe.apply(blurred)

    return image, enhanced
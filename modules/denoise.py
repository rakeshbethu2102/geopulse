# Denoising module
import cv2
import numpy as np


def denoise_between_contours(image, contour):

    output = image.copy()

    height, width = image.shape

    mask = np.zeros_like(image)

    for x, y in contour:

        top = max(0, y - 120)
        bottom = min(height, y)

        mask[top:bottom, x] = 255

    denoised = cv2.fastNlMeansDenoising(image, None, 10, 7, 21)

    output[mask == 255] = denoised[mask == 255]

    return output
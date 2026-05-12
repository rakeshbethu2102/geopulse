# Visualization module
import cv2
import numpy as np


def draw_contour(image, contour):

    output = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)

    for i in range(len(contour) - 1):

        x1, y1 = contour[i]
        x2, y2 = contour[i + 1]

        cv2.line(output, (x1, y1), (x2, y2), (0, 0, 255), 2)

    return output
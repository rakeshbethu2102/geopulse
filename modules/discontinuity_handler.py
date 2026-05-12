# Discontinuity handling module
import numpy as np


def smooth_contour(contour):

    smoothed = []

    for i in range(len(contour)):

        x, y = contour[i]

        neighbors = []

        for j in range(max(0, i - 5), min(len(contour), i + 5)):
            neighbors.append(contour[j][1])

        avg_y = int(np.mean(neighbors))

        smoothed.append((x, avg_y))

    return smoothed
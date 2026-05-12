# Contour tracking module
import numpy as np


def trace_bottom_contour(energy_map, start_y=None):

    height, width = energy_map.shape

    contour = []

    # Automatically start near lower half
    if start_y is None:
        start_y = int(height * 0.65)

    current_y = start_y

    for x in range(width):

        search_top = max(0, current_y - 12)
        search_bottom = min(height, current_y + 12)

        best_score = -999999
        best_y = current_y

        for y in range(search_top, search_bottom):
            ridge_strength = int(energy_map[y, x])

            # Smoothness constraint
            smooth_penalty = abs(y - current_y) * 3

            # Final score
            score = ridge_strength - smooth_penalty

            if score > best_score:
                best_score = score
                best_y = y

        contour.append((x, best_y))
        current_y = best_y

    return contour
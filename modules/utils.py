# Utility functions module
import os


def ensure_output_folder(path):

    if not os.path.exists(path):
        os.makedirs(path)
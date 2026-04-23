import os
import cv2
import numpy as np


def apply_color_filter(image, filter_type):
    """Apply the specified color filter to the image."""
    filtered_image = image.copy()

    if filter_type == "original":
        return filtered_image

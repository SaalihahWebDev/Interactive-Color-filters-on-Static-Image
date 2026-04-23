import os
import cv2
import numpy as np


def apply_color_filter(image, filter_type):
    """Apply the specified color filter to the image."""
    filtered_image = image.copy()

    if filter_type == "original":
        return filtered_image

    elif filter_type == "red_tint":
        filtered_image[:, :, 1] = 0
        filtered_image[:, :, 0] = 0

    elif filter_type == "blue_tint":
        filtered_image[:, :, 1] = 0
        filtered_image[:, :, 2] = 0

    elif filter_type == "green_tint":
        filtered_image[:, :, 0] = 0
        filtered_image[:, :, 2] = 0

    elif filter_type == "increase_red":
        filtered_image[:, :, 2] = cv2.add(filtered_image[:, :, 2], 50)

    elif filter_type == "decrease_blue":
        filtered_image[:, :, 0] = cv2.subtract(filtered_image[:, :, 0], 50)

    return filtered_image


image_path = 'example.jpg'
image = cv2.imread(image_path)

if image is None:
    print(f"Error: Image not found at '{image_path}'!")
    raise SystemExit(1)

image = cv2.resize(image, (1200, 800))

output_dir = "outputs"
os.makedirs(output_dir, exist_ok=True)

filters = [
    "original",
    "red_tint",
    "blue_tint",
    "green_tint",
    "increase_red",
    "decrease_blue",
]

print(f"Source image: {image_path} ({image.shape[1]}x{image.shape[0]})")
print(f"Saving {len(filters)} filtered variants to '{output_dir}/'\n")

for filter_type in filters:
    filtered_image = apply_color_filter(image, filter_type)
    out_path = os.path.join(output_dir, f"{filter_type}.jpg")
    cv2.imwrite(out_path, filtered_image)
    print(f"  [{filter_type:>14}] -> {out_path}")

print("\nDone.")

from pathlib import Path
from PIL import Image
import numpy as np


def load_images(folder_path):
    print("\n[LOAD] Loading input images...")
    print(f"[LOAD] Input directory: {folder_path}")

    folder = Path(folder_path)

    if not folder.is_dir():
        raise FileNotFoundError(
            f"Directory not found: {folder_path}"
        )

    supported_formats = {".png", ".jpg", ".jpeg"}

    image_paths = sorted([
        path for path in folder.iterdir()
        if path.is_file()
        and path.suffix.lower() in supported_formats
    ])

    images = []

    for path in image_paths:
        with Image.open(path) as original:
            print(f"\n[LOAD] File: {path.name}")
            print(f"[LOAD] Dimensions: {original.size}")
            print(f"[LOAD] Format: {original.format}")
            print(f"[LOAD] Mode: {original.mode}")

            image = original.convert("RGB")
            images.append(image)

    print(f"\n[LOAD] Total images loaded: {len(images)}")

    return images


def resize_images(images, target_width, target_height):
    print("\n[RESIZE] Checking image dimensions...")

    resized_images = []
    target_size = (target_width, target_height)

    for index, image in enumerate(images, start=1):

        print(f"\n[RESIZE] Processing image {index}")
        print(f"[RESIZE] Original size: {image.size}")
        print(f"[RESIZE] Target size: {target_size}")

        if image.size == target_size:
            print("[RESIZE] Resizing not required")
            resized_images.append(image)
        else:
            resized_image = image.resize(
                target_size,
                Image.Resampling.LANCZOS
            )

            resized_images.append(resized_image)

            print("[RESIZE] Resizing completed")
            print(f"[RESIZE] New size: {resized_image.size}")

    return resized_images

def convert_to_arrays(images):
    print("\n[ARRAY] Converting images to NumPy arrays...")

    image_arrays = []

    for index, image in enumerate(images, start=1):
        image_array = np.array(image)

        print(f"\n[ARRAY] Image {index}")
        print(f"[ARRAY] Shape: {image_array.shape}")
        print(f"[ARRAY] Data type: {image_array.dtype}")
        print(f"[ARRAY] First pixel: {image_array[0, 0]}")

        image_arrays.append(image_array)

    print(f"\n[ARRAY] Total arrays: {len(image_arrays)}")

    return image_arrays

def save_image(image_array, output_path, ppi):
    print("\n[SAVE] Preparing output image...")

    path = Path(output_path)

    path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    image = Image.fromarray(image_array)

    print(f"[SAVE] Image dimensions: {image.size}")
    print(f"[SAVE] Resolution metadata: {ppi} PPI")
    print(f"[SAVE] Output path: {path}")

    image.save(
        path,
        format="PNG",
        dpi=(ppi, ppi)
    )

    print("[SAVE] Image saved successfully")
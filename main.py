from PIL import Image
import numpy as np
from utils.image_utils import (
    load_images,
    resize_images,
    convert_to_arrays
)

from utils.validation_utils import (
    validate_images,
    validate_aspect_ratio
)

from utils.lenticular_utils import (
    calculate_ppi,
    calculate_target_ppi,
    calculate_target_dimensions,
    calculate_strip_width
)

from utils.interlace_utils import interlace_images
from utils.image_utils import save_image
from utils.verification_utils import verify_interlaced_image

def process_images(
    input_folder,
    print_width,
    print_height,
    lpi,
    minimum_ppi,
    direction,
    whole_pixel_strips=False
):
    print("\n" + "=" * 50)
    print("LENTICULAR IMAGE GENERATOR")
    print("=" * 50)

    if direction not in ("left-right", "top-bottom"):
        raise ValueError("Invalid animation direction")

    # Step 1: Load images
    images = load_images(input_folder)

    # Step 2: Validate images
    validate_images(images)

    validate_aspect_ratio(
        images[0],
        print_width,
        print_height
    )

    frame_count = len(images)

    # Step 3: Calculate original PPI
    horizontal_ppi, vertical_ppi = calculate_ppi(
        images[0],
        print_width,
        print_height
    )

    original_ppi = max(horizontal_ppi, vertical_ppi)

    # Step 4: Determine target PPI
    target_ppi = calculate_target_ppi(
        original_ppi,
        minimum_ppi,
        lpi,
        frame_count,
        whole_pixel_strips
    )

    # Step 5: Calculate target dimensions
    target_width, target_height = calculate_target_dimensions(
        print_width,
        print_height,
        target_ppi
    )

    # Step 6: Resize images if necessary
    images = resize_images(
        images,
        target_width,
        target_height
    )

    # Step 7: Recalculate actual PPI after resizing
    horizontal_ppi, vertical_ppi = calculate_ppi(
        images[0],
        print_width,
        print_height
    )

    # Step 8: Select PPI based on animation direction
    if direction == "left-right":
        effective_ppi = horizontal_ppi
    else:
        effective_ppi = vertical_ppi

    print(f"\n[DIRECTION] Animation: {direction}")
    print(f"[DIRECTION] Selected PPI: {effective_ppi:.4f}")

    # Step 9: Calculate strip width
    strip_width = calculate_strip_width(
        effective_ppi,
        lpi,
        frame_count
    )

    # Step 10: Convert images to arrays
    image_arrays = convert_to_arrays(images)

    print("\n" + "=" * 50)
    print("IMAGE PREPARATION COMPLETED")
    print("=" * 50)

    print(f"Frame count: {frame_count}")
    print(f"Image dimensions: {images[0].size}")
    print(f"Effective PPI: {effective_ppi:.4f}")
    print(f"Sheet LPI: {lpi}")
    print(f"Strip width: {strip_width:.6f}")
    print(f"Animation direction: {direction}")

    return image_arrays, strip_width, horizontal_ppi, vertical_ppi

if __name__ == "__main__":

    direction = "left-right"

    image_arrays, strip_width, ppi_x, ppi_y = process_images(
        input_folder="input",
        print_width=4,
        print_height=2.25,
        lpi=50,
        minimum_ppi=600,
        direction=direction,
        whole_pixel_strips=True
    )

    interlaced_array = interlace_images(
        image_arrays=image_arrays,
        strip_width=strip_width,
        direction=direction,
        debug=True
    )


    is_valid = verify_interlaced_image(
        image_arrays=image_arrays,
        interlaced_array=interlaced_array,
        strip_width=strip_width,
        direction=direction,
        debug=True
    )

    if not is_valid:
        raise RuntimeError(
            "Interlaced image failed verification"
    )
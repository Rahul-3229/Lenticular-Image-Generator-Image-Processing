def validate_images(images):
    print("\n[VALIDATION] Validating input images...")

    if len(images) < 2:
        raise ValueError(
            "At least two images are required."
        )

    reference_size = images[0].size

    print(f"[VALIDATION] Frame count: {len(images)}")
    print(f"[VALIDATION] Reference size: {reference_size}")

    for index, image in enumerate(images, start=1):

        if image.size != reference_size:
            raise ValueError(
                f"Image {index} has dimensions {image.size}, "
                f"expected {reference_size}"
            )

        print(f"[VALIDATION] Image {index}: Passed")

    print("[VALIDATION] All images have identical dimensions")


def validate_aspect_ratio(
    image,
    print_width,
    print_height,
    tolerance=0.01
):
    print("\n[VALIDATION] Checking aspect ratio...")

    if print_width <= 0 or print_height <= 0:
        raise ValueError("Print dimensions must be positive")

    image_ratio = image.width / image.height
    print_ratio = print_width / print_height

    difference = abs(image_ratio / print_ratio - 1)

    print(f"[VALIDATION] Image ratio: {image_ratio:.6f}")
    print(f"[VALIDATION] Print ratio: {print_ratio:.6f}")
    print(f"[VALIDATION] Difference: {difference:.4%}")

    if difference > tolerance:
        raise ValueError(
            "Image and print aspect ratios do not match. "
            "Crop the images before proceeding."
        )

    print("[VALIDATION] Aspect ratio check passed")
import math


def calculate_ppi(image, print_width, print_height):
    print("\n[PPI] Calculating effective image resolution...")

    if print_width <= 0 or print_height <= 0:
        raise ValueError("Print dimensions must be positive")

    horizontal_ppi = image.width / print_width
    vertical_ppi = image.height / print_height

    print(f"[PPI] Image width: {image.width} pixels")
    print(f"[PPI] Image height: {image.height} pixels")
    print(f"[PPI] Print width: {print_width} inches")
    print(f"[PPI] Print height: {print_height} inches")

    print(f"[PPI] Horizontal PPI: {horizontal_ppi:.4f}")
    print(f"[PPI] Vertical PPI: {vertical_ppi:.4f}")

    return horizontal_ppi, vertical_ppi


def calculate_target_ppi(
    original_ppi,
    minimum_ppi,
    lpi,
    frame_count,
    whole_pixel_strips=False
):
    print("\n[PPI] Determining target resolution...")

    if original_ppi <= 0 or minimum_ppi <= 0 or lpi <= 0:
        raise ValueError("PPI and LPI must be positive")

    if frame_count < 2:
        raise ValueError("At least two frames are required")

    required_ppi = max(original_ppi, minimum_ppi)

    print(f"[PPI] Original PPI: {original_ppi:.4f}")
    print(f"[PPI] Minimum PPI: {minimum_ppi}")
    print(f"[PPI] Required PPI: {required_ppi:.4f}")

    if whole_pixel_strips:
        ppi_interval = lpi * frame_count

        target_ppi = (
            math.ceil(required_ppi / ppi_interval)
            * ppi_interval
        )

        print(f"[PPI] PPI interval: {ppi_interval}")
        print("[PPI] Whole-pixel strip strategy enabled")

    else:
        target_ppi = required_ppi

        print("[PPI] Fractional strip widths allowed")

    print(f"[PPI] Selected target PPI: {target_ppi:.4f}")

    return target_ppi


def calculate_target_dimensions(
    print_width,
    print_height,
    target_ppi
):
    print("\n[DIMENSIONS] Calculating target dimensions...")

    target_width = round(print_width * target_ppi)
    target_height = round(print_height * target_ppi)

    if target_width < 1 or target_height < 1:
        raise ValueError("Invalid target image dimensions")

    print(f"[DIMENSIONS] Print width: {print_width} inches")
    print(f"[DIMENSIONS] Print height: {print_height} inches")
    print(f"[DIMENSIONS] Target PPI: {target_ppi}")
    print(f"[DIMENSIONS] Target width: {target_width} px")
    print(f"[DIMENSIONS] Target height: {target_height} px")

    return target_width, target_height


def calculate_strip_width(ppi, lpi, frame_count):
    print("\n[INTERLACE] Calculating strip width...")

    if ppi <= 0 or lpi <= 0 or frame_count < 2:
        raise ValueError("Invalid interlacing parameters")

    pixels_per_lens = ppi / lpi
    strip_width = pixels_per_lens / frame_count

    print(f"[INTERLACE] Effective PPI: {ppi:.4f}")
    print(f"[INTERLACE] Sheet LPI: {lpi}")
    print(f"[INTERLACE] Frame count: {frame_count}")
    print(f"[INTERLACE] Pixels per lens: {pixels_per_lens:.6f}")
    print(f"[INTERLACE] Pixels per strip: {strip_width:.6f}")

    if strip_width < 1:
        raise ValueError(
            "Resolution is insufficient for this frame count"
        )

    if math.isclose(
        strip_width,
        round(strip_width),
        rel_tol=0,
        abs_tol=1e-9
    ):
        print("[INTERLACE] Whole-pixel strip width")
    else:
        print("[INTERLACE] Fractional strip width detected")
        print("[INTERLACE] Fractional slicing logic required")

    return strip_width
import numpy as np
import math


def interlace_images(
    image_arrays,
    strip_width,
    direction,
    debug=True
):
    print("\n[INTERLACE] Starting image interlacing...")

    frame_count = len(image_arrays)

    # Validate parameters
    if frame_count < 2:
        raise ValueError("At least two frames are required")

    if not math.isfinite(strip_width) or strip_width < 1:
        raise ValueError("Invalid strip width")

    if direction not in ("left-right", "top-bottom"):
        raise ValueError("Invalid animation direction")

    # Retrieve image dimensions
    height, width, channels = image_arrays[0].shape

    print(f"[INTERLACE] Frame count: {frame_count}")
    print(f"[INTERLACE] Image width: {width}")
    print(f"[INTERLACE] Image height: {height}")
    print(f"[INTERLACE] Channels: {channels}")
    print(f"[INTERLACE] Strip width: {strip_width:.6f}")
    print(f"[INTERLACE] Direction: {direction}")

    # Validate array dimensions and data types
    for index, array in enumerate(image_arrays):
        if array.shape != image_arrays[0].shape:
            raise ValueError(
                f"Frame {index + 1} has mismatched dimensions"
            )

        if array.dtype != image_arrays[0].dtype:
            raise ValueError(
                f"Frame {index + 1} has mismatched data type"
            )

        print(f"[VALIDATION] Frame {index + 1}: Passed")

    # Initialize output array
    output_array = np.zeros_like(image_arrays[0])

    print(f"[INTERLACE] Output shape: {output_array.shape}")
    print("[INTERLACE] Empty output array created")

    # Determine slicing axis
    if direction == "left-right":
        slicing_length = width
        print("[INTERLACE] Performing vertical slicing")
    else:
        slicing_length = height
        print("[INTERLACE] Performing horizontal slicing")

    total_strips = math.ceil(slicing_length / strip_width)

    print(f"[INTERLACE] Slicing length: {slicing_length}")
    print(f"[INTERLACE] Estimated strips: {total_strips}")

    processed_strips = 0
    copied_pixels = 0

    # Slice and combine images
    for strip_index in range(total_strips):

        frame_index = strip_index % frame_count

        start = round(strip_index * strip_width)

        end = min(
            round((strip_index + 1) * strip_width),
            slicing_length
        )

        if start >= slicing_length:
            break

        if end <= start:
            continue

        source_image = image_arrays[frame_index]

        if direction == "left-right":

            strip = source_image[:, start:end, :]

            output_array[:, start:end, :] = strip

        else:

            strip = source_image[start:end, :, :]

            output_array[start:end, :, :] = strip

        processed_strips += 1
        copied_pixels += end - start

        if debug:
            print(
                f"[SLICE] Strip: {strip_index + 1} | "
                f"Frame: {frame_index + 1} | "
                f"Start: {start} | "
                f"End: {end} | "
                f"Thickness: {end - start} px | "
                f"Shape: {strip.shape}"
            )

    # Verify that the entire slicing axis was filled
    if copied_pixels != slicing_length:
        raise RuntimeError("Incomplete interlacing")

    print("\n[INTERLACE] Interlacing completed")
    print(f"[INTERLACE] Processed strips: {processed_strips}")
    print(f"[INTERLACE] Axis pixels filled: {copied_pixels}")
    print(f"[INTERLACE] Final shape: {output_array.shape}")

    return output_array
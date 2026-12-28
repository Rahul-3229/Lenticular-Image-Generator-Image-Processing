import numpy as np
import math


def verify_interlaced_image(
    image_arrays,
    interlaced_array,
    strip_width,
    direction,
    debug=True
):
    print("\n[VERIFY] Starting verification...")

    frame_count = len(image_arrays)

    if frame_count < 2:
        raise ValueError("At least two frames are required")

    if not math.isfinite(strip_width) or strip_width < 1:
        raise ValueError("Invalid strip width")

    if direction not in ("left-right", "top-bottom"):
        raise ValueError("Invalid animation direction")

    reference_shape = image_arrays[0].shape
    reference_dtype = image_arrays[0].dtype

    # Validate source arrays
    for index, array in enumerate(image_arrays):
        if array.shape != reference_shape:
            raise ValueError(
                f"Frame {index + 1} has an invalid shape"
            )

        if array.dtype != reference_dtype:
            raise ValueError(
                f"Frame {index + 1} has an invalid data type"
            )

    # Validate output
    if interlaced_array.shape != reference_shape:
        raise ValueError("Output dimensions do not match")

    if interlaced_array.dtype != reference_dtype:
        raise ValueError("Output data type does not match")

    height, width, channels = reference_shape

    print(f"[VERIFY] Frame count: {frame_count}")
    print(f"[VERIFY] Output shape: {reference_shape}")
    print(f"[VERIFY] Data type: {reference_dtype}")
    print(f"[VERIFY] Strip width: {strip_width}")
    print(f"[VERIFY] Direction: {direction}")

    slicing_length = (
        width if direction == "left-right"
        else height
    )

    # Calculate all expected strip boundaries
    total_strips = math.ceil(
        slicing_length / strip_width
    )

    boundaries = np.rint(
        np.arange(total_strips + 1) * strip_width
    ).astype(np.int64)

    # Determine which strip owns each pixel position
    positions = np.arange(slicing_length)

    strip_indices = np.searchsorted(
        boundaries,
        positions,
        side="right"
    ) - 1

    # Determine which frame owns each position
    frame_indices = strip_indices % frame_count

    print(f"[VERIFY] Slicing length: {slicing_length}")
    print(f"[VERIFY] Expected strips: {total_strips}")

    mismatched_pixels = 0
    verified_pixels = 0

    # Verify pixel ownership for each frame
    for frame_index in range(frame_count):

        mask = frame_indices == frame_index

        if direction == "left-right":

            expected = image_arrays[frame_index][:, mask, :]
            actual = interlaced_array[:, mask, :]

        else:

            expected = image_arrays[frame_index][mask, :, :]
            actual = interlaced_array[mask, :, :]

        # Compare all RGB channels
        differences = np.any(
            expected != actual,
            axis=-1
        )

        frame_mismatches = np.count_nonzero(differences)
        frame_pixels = differences.size

        mismatched_pixels += frame_mismatches
        verified_pixels += frame_pixels

        if debug:
            print(f"\n[VERIFY] Frame {frame_index + 1}")
            print(f"[VERIFY] Selected positions: {mask.sum()}")
            print(f"[VERIFY] Pixels checked: {frame_pixels}")
            print(f"[VERIFY] Mismatches: {frame_mismatches}")

            if frame_mismatches == 0:
                print("[VERIFY] Status: PASSED")
            else:
                print("[VERIFY] Status: FAILED")

    total_pixels = height * width

    success = (
        mismatched_pixels == 0
        and verified_pixels == total_pixels
    )

    print("\n" + "=" * 50)
    print("VERIFICATION SUMMARY")
    print("=" * 50)

    print(f"Total image pixels: {total_pixels}")
    print(f"Verified pixels: {verified_pixels}")
    print(f"Mismatched pixels: {mismatched_pixels}")

    print(
        f"Accuracy: "
        f"{(verified_pixels - mismatched_pixels) / total_pixels:.6%}"
    )

    print(f"Result: {'PASSED' if success else 'FAILED'}")

    return success
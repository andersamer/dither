#!/usr/bin/python

import subprocess
import sys
from pathlib import Path

def halftone_dither(input_path, output_path=None, tint_color="#5bc0be", dither_matrix="o4x4,3"):
    input_path = Path(input_path)
    if not input_path.exists():
        raise FileNotFoundError(f"Input file '{input_path}' does not exist.")

    if output_path is None:
        output_path = input_path.with_name(f"{input_path.stem}_halftoned.png")

    cmd = [
        "magick",                            # or "convert" if using older versions
        str(input_path),
        "-resize", "800x",                   # Optional: resize to control granularity
        "-colorspace", "Gray",               # Convert to grayscale
        "-ordered-dither", dither_matrix,    # Apply halftone-style dither
        "-fill", tint_color,                 # Tint color (e.g., cyan/teal)
        "-tint", "100",                      # Apply tint
        str(output_path)
    ]

    try:
        subprocess.run(cmd, check=True)
        print(f"Halftone image saved to: {output_path}")
    except subprocess.CalledProcessError as e:
        print("ImageMagick command failed:", e)
        sys.exit(1)

# Example usage
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Apply halftone dithering to an image using ImageMagick.")
    parser.add_argument("input", help="Path to input image")
    parser.add_argument("-o", "--output", help="Path to output image")
    parser.add_argument("-c", "--color", default="#5bc0be", help="Monochrome tint color (default: teal)")
    parser.add_argument("-d", "--dither", default="o4x4,4", help="Ordered dither pattern (e.g. o8x8, o4x4, h8x8a)")

    args = parser.parse_args()

    halftone_dither(args.input, args.output, args.color, args.dither)

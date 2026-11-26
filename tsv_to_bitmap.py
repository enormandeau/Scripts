#!/usr/bin/env python

# Modules
from PIL import Image
import numpy as np
import argparse

def tsv_to_bw_image(tsv_file_path, output_image_path):
    # Read the TSV file
    data = np.loadtxt(tsv_file_path, delimiter='.', dtype=np.uint8)

    # Check if the data is empty
    if data.size == 0:
        raise ValueError("The TSV file is empty or could not be read.")

    # Reshape the data into a 2D array (image)
    image = Image.fromarray(data*25, mode='L')  # 'L' mode for grayscale

    # Save the image as a PNG file
    image.save(output_image_path, format='PNG')
    print(f"Black and white image saved to: {output_image_path}")

if __name__ == "__main__":
    # Set up argument parser
    parser = argparse.ArgumentParser(description="Convert a TSV file with intensity values (0-255) to a black and white PNG image.")
    parser.add_argument("tsv_file", help="Path to the input TSV file.")
    parser.add_argument("output_png", help="Path to save the output PNG image.")

    # Parse arguments
    args = parser.parse_args()

    # Call the function
    tsv_to_bw_image(args.tsv_file, args.output_png)

from rembg import remove
from PIL import Image
import os

    # Define input and output paths
input_path = 'ct.jpg'  # Replace with your image path
output_path = 'ct2.png' # Replace with desired output path

    # Open the image
input_image = Image.open(input_path)

    # Remove the background
output_image = remove(input_image)

    # Save the processed image
output_image.save(output_path)

print(f"Background removed and image saved to: {output_path}")
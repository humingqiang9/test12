import cv2
import numpy as np
import os
import random
import string

# Load an image from the local directory
image_path = 'example.jpg'  # Replace with your image path
image = cv2.imread(image_path)

if image is None:
    print(f"Error: Could not load image from {image_path}")
else:
    print("Image loaded successfully.")

    # Generate a random filename for the new Python script
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    new_filename = f"{random_name}.py"

    # Define the content for the new script
    script_content = f'''import cv2
# This script was randomly generated.
# It attempts to load and display an image named 'example.jpg'.

image = cv2.imread('example.jpg')
if image is not None:
    print("Image loaded successfully in the generated script: {new_filename}")
    # Note: cv2.imshow is omitted for compatibility.
else:
    print("Could not load image in the generated script: {new_filename}")
'''

    # Write the content to the new file
    with open(new_filename, 'w') as f:
        f.write(script_content)

    print(f"New script saved as {new_filename}.")
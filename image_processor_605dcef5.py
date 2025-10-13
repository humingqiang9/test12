import cv2
import numpy as np
import os

# Load an image from file.
# Replace 'path/to/your/image.jpg' with the actual path to your image.
image_path = 'path/to/your/image.jpg'
image = cv2.imread(image_path)

# Check if the image was loaded successfully.
if image is None:
    print("Error: Could not load image.")
    exit()

# Display the image in a window named 'Image'.
cv2.imshow('Image', image)

# Wait for a key press indefinitely. The window will close when a key is pressed.
cv2.waitKey(0)

# Destroy all OpenCV windows.
cv2.destroyAllWindows()

# Save the loaded image to a new file.
# Generate a random filename for the output.
import random
import string
random_filename = 'output_' + ''.join(random.choices(string.ascii_letters + string.digits, k=8)) + '.jpg'
cv2.imwrite(random_filename, image)

print(f"Image saved as {random_filename}")
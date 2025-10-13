import cv2
import numpy as np
import os

# Load an image from the local directory
image_path = 'example.jpg'  # Replace with your image path
image = cv2.imread(image_path)

if image is None:
    print(f"Error: Could not load image from {image_path}")
else:
    # Display the image in a window
    cv2.imshow('Loaded Image', image)
    print("Press any key in the image window to close it...")
    cv2.waitKey(0)  # Wait for a key press
    cv2.destroyAllWindows()  # Close the window

    # Generate a random filename for the new Python script
    import random
    import string
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    new_filename = f"{random_name}.py"

    # Save this script as the randomly named file
    # Note: This is just a representation. In practice, you'd write the source code of the current script to the new file.
    # For demonstration, we'll just copy the content of this file to the new file.
    script_content = '''import cv2
import numpy as np
import os

# Load an image from the local directory
image_path = 'example.jpg'  # Replace with your image path
image = cv2.imread(image_path)

if image is None:
    print(f"Error: Could not load image from {image_path}")
else:
    # Display the image in a window
    cv2.imshow('Loaded Image', image)
    print("Press any key in the image window to close it...")
    cv2.waitKey(0)  # Wait for a key press
    cv2.destroyAllWindows()  # Close the window

    # Generate a random filename for the new Python script
    import random
    import string
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    new_filename = f"{random_name}.py"

    # This script is now saved with a random name.
    print(f"This script has been saved as {new_filename}. It can load and display an image.")
'''
    with open(new_filename, 'w') as f:
        f.write(script_content)

    print(f"Script saved as {new_filename}. It can load and display an image.")
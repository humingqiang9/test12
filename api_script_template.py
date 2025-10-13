import requests
import random
import string

# Configuration
API_URL = "https://jsonplaceholder.typicode.com/posts/1"  # Example API
OUTPUT_DIR = "/workspace"

def generate_random_filename(length=8, prefix="api_output_", suffix=".py"):
    """Generates a random filename."""
    random_part = ''.join(random.choices(string.ascii_letters + string.digits, k=length))
    return f"{prefix}{random_part}{suffix}"

def fetch_and_save_api_data():
    """Fetches data from the API and saves it to a randomly named Python file."""
    try:
        print(f"Fetching data from {API_URL}...")
        response = requests.get(API_URL)
        response.raise_for_status()  # Raise an exception for bad status codes

        data = response.json()

        random_filename = generate_random_filename()
        full_path = f"{OUTPUT_DIR}/{random_filename}"

        with open(full_path, 'w') as f:
            f.write("# Fetched API Data\n")
            f.write(f"api_data = {repr(data)}\n")

        print(f"Data successfully fetched and saved to {full_path}")

    except requests.exceptions.RequestException as e:
        print(f"An error occurred while fetching the API: {e}")
    except IOError as e:
        print(f"An error occurred while writing the file: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_and_save_api_data()

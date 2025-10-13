import requests
import json
import os
import uuid

def fetch_and_save_api_data(url, output_dir="./api_output"):
    """
    Fetches data from a REST API and saves it to a randomly named JSON file.

    Args:
        url (str): The URL of the REST API endpoint.
        output_dir (str): The directory to save the output file. Defaults to './api_output'.

    Returns:
        str: The path to the saved file, or None on failure.
    """
    try:
        print(f"Making request to: {url}")
        response = requests.get(url)
        response.raise_for_status()  # Raises an HTTPError for bad responses (4xx or 5xx)

        # Create the output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)

        # Generate a random filename using uuid
        random_filename = f"{uuid.uuid4()}.json"
        output_path = os.path.join(output_dir, random_filename)

        # Write the response content (JSON) to the file
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(response.json(), f, indent=4)

        print(f"Data successfully saved to {output_path}")
        return output_path

    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError as conn_err:
        print(f"Connection error occurred: {conn_err}")
    except requests.exceptions.Timeout as timeout_err:
        print(f"Timeout error occurred: {timeout_err}")
    except requests.exceptions.RequestException as req_err:
        print(f"An error occurred during the request: {req_err}")
    except json.JSONDecodeError as json_err:
        print(f"Error decoding JSON response: {json_err}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

    return None

if __name__ == "__main__":
    # Example API: JSONPlaceholder, a fake online REST API for testing
    API_URL = "https://jsonplaceholder.typicode.com/posts/1"
    saved_file_path = fetch_and_save_api_data(API_URL)
    if saved_file_path:
        print(f"Script completed. Output file: {saved_file_path}")
    else:
        print("Script failed to retrieve or save data.")

    # As requested, save this script itself to a randomly named .py file
    import shutil
    random_script_name = f"{uuid.uuid4()}.py"
    shutil.copyfile(__file__, random_script_name)
    print(f"This script has also been saved with a random name: {random_script_name}")
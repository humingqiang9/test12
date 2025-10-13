import requests
import random
import string

def random_filename():
  """Generates a random filename consisting of 10 random letters followed by '.py'."""
  random_name = ''.join(random.choices(string.ascii_letters, k=10))
  return f"{random_name}.py"

# Example API endpoint (JSONPlaceholder is a common fake API for testing)
api_url = "https://jsonplaceholder.typicode.com/posts/1"

try:
  response = requests.get(api_url)
  response.raise_for_status()  # Raises an HTTPError for bad responses (4xx or 5xx)

  # Get the API response data
  api_data = response.json()

  # Generate a random filename
  filename = random_filename()

  # Save the API response data to the randomly named file
  with open(filename, 'w') as f:
    f.write(str(api_data))

  print(f"API response saved to {filename}")

except requests.exceptions.RequestException as e:
  print(f"An error occurred while fetching data from the API: {e}")
except IOError as e:
  print(f"An error occurred while writing the file: {e}")

import requests
from bs4 import BeautifulSoup
import random
import string

def scrape_page_title(url):
    """
    Scrapes the title from a given URL.

    Args:
        url (str): The URL of the page to scrape.

    Returns:
        str: The title of the page, or an error message.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes
        soup = BeautifulSoup(response.text, 'html.parser')
        title_tag = soup.find('title')
        if title_tag:
            return title_tag.get_text(strip=True)
        else:
            return "Title tag not found"
    except requests.exceptions.RequestException as e:
        return f"Error fetching URL: {e}"
    except Exception as e:
        return f"An error occurred: {e}"

def generate_random_filename(extension=".py"):
    """Generates a random filename."""
    random_string = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"{random_string}{extension}"

if __name__ == "__main__":
    # Example URL, replace with your target URL
    url_to_scrape = "https://httpbin.org/html"  # A test page that often has a title

    title = scrape_page_title(url_to_scrape)
    print(f"Scraped Title: {title}")

    # Generate a random filename and save the title
    filename = generate_random_filename(".txt")  # Saving title to a .txt file for clarity
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(f"URL: {url_to_scrape}\n")
        f.write(f"Title: {title}\n")

    print(f"Title saved to {filename}")

    # Create the script itself as a randomly named .py file
    script_content = '''import requests
from bs4 import BeautifulSoup
import random
import string

def scrape_page_title(url):
    """
    Scrapes the title from a given URL.

    Args:
        url (str): The URL of the page to scrape.

    Returns:
        str: The title of the page, or an error message.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes
        soup = BeautifulSoup(response.text, 'html.parser')
        title_tag = soup.find('title')
        if title_tag:
            return title_tag.get_text(strip=True)
        else:
            return "Title tag not found"
    except requests.exceptions.RequestException as e:
        return f"Error fetching URL: {e}"
    except Exception as e:
        return f"An error occurred: {e}"

def generate_random_filename(extension=".py"):
    """Generates a random filename."""
    random_string = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"{random_string}{extension}"

if __name__ == "__main__":
    # Example URL, replace with your target URL
    url_to_scrape = "https://httpbin.org/html"

    title = scrape_page_title(url_to_scrape)
    print(f"Scraped Title: {title}")

    # Generate a random filename and save the title
    filename = generate_random_filename(".txt")
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(f"URL: {url_to_scrape}\\n")
        f.write(f"Title: {title}\\n")

    print(f"Title saved to {filename}")
'''

    script_filename = generate_random_filename(".py")
    with open(script_filename, 'w', encoding='utf-8') as f:
        f.write(script_content)

    print(f"Python script saved to {script_filename}")

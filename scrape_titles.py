#!/usr/bin/env python3
"""
A simple web scraper to extract and print the title of a given webpage.
"""

import requests
from bs4 import BeautifulSoup
import sys


def scrape_page_title(url: str) -> str:
    """
    Scrapes the title from the given URL.

    Args:
        url: The URL of the webpage to scrape.

    Returns:
        The title of the page as a string, or an error message.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)

        soup = BeautifulSoup(response.text, 'html.parser')
        title_tag = soup.find('title')

        if title_tag:
            return title_tag.get_text(strip=True)
        else:
            return "[No Title Found]"

    except requests.exceptions.RequestException as e:
        return f"[Error fetching URL: {e}]"
    except Exception as e:
        return f"[An error occurred: {e}]"


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python scrape_titles.py <URL>")
        sys.exit(1)

    url = sys.argv[1]
    title = scrape_page_title(url)
    print(f"Title of {url}: {title}")

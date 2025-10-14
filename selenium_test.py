from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.options import Options
import time

# Set up Firefox options for headless mode
firefox_options = Options()
firefox_options.add_argument("--headless")  # Run in headless mode

# Initialize the Firefox WebDriver
driver = webdriver.Firefox(options=firefox_options)

try:
    # Open Google
    driver.get("https://www.google.com")

    # Add a small delay to see the page load
    time.sleep(2)

    print("Successfully opened Google.")

finally:
    # Close the browser
    driver.quit()

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import sys

# Configure Chrome options for cloud/headless
chrome_options = Options()
chrome_options.add_argument("--headless")  # Run without GUI
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")

# Automatically download and set up ChromeDriver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=chrome_options)

try:
    print("Navigating to Wikipedia...")
    driver.get("https://www.wikipedia.org/")
    
    expected_title = "Wikipedia"
    actual_title = driver.title
    
    print(f"Expected Title: {expected_title}")
    print(f"Actual Title: {actual_title}")
    
    if expected_title in actual_title:
        print(f"✅ Validation Successful: Title is '{actual_title}'")
    else:
        print(f"❌ Validation Failed: Expected '{expected_title}' but got '{actual_title}'")
        sys.exit(1)
        
except Exception as e:
    print(f"❌ Error occurred: {str(e)}")
    sys.exit(1)
    
finally:
    driver.quit()
    print("Test completed.")

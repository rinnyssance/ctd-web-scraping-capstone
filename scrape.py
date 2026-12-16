# Microscopy Resource Explorer

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd

# Target website
URL = "https://idr.openmicroscopy.org/about/studies.html"

# Configure Chrome WebDriver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

try:
    # Open the website
    driver.get(URL)

    # Wait until the table contains data
    WebDriverWait(driver, 20).until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, "table td")
        )
    )

    print("Page title:", driver.title)

    # Extract the entire table in one operation
    records = driver.execute_script("""
        return Array.from(
            document.querySelector("table").rows
        ).map(row =>
            Array.from(row.querySelectorAll("td"))
                .map(cell => cell.innerText.trim())
        ).filter(row => row.length > 0);
    """)

    # Convert records into a DataFrame
    df = pd.DataFrame(records)

        # Assign descriptive column names
    df.columns = [
        "study_id",
        "image_count",
        "plane_count",
        "size_tb",
        "image_dimensions",
        "extra"
    ]

    # Export raw data to CSV
    df.to_csv("microscopy_raw.csv", index=False)

    print("Raw data saved successfully.")



    # Display the results
    print(df.head())
    print("Dataset shape:", df.shape)

finally:
    # Close the browser safely
    driver.quit()
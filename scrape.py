# Microscopy Resource Explorer
# Import libraries for web scraping and data analysis

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd

# Define the target website
URL = "https://idr.openmicroscopy.org/about/studies.html"
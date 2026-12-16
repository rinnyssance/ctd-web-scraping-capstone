# Microscopy Resource Explorer

A scientific data discovery tool for exploring
publicly available microscopy datasets.

## Purpose

This project aims to make biological imaging
datasets easier to discover, compare, and explore.

## Data Source

Image Data Resource (IDR)
https://idr.openmicroscopy.org/

## Technologies

- Python
- Selenium
- Pandas
- SQLite
- Streamlit

## Setup and Installation

### Requirements

- Python 3
- Google Chrome
- Git

### Installation

Clone the repository:

```bash
git clone https://github.com/rinnyssance/ctd-web-scraping-capstone.git
cd ctd-web-scraping-capstone
```

Install the required Python packages:

```bash
python -m pip install selenium webdriver-manager pandas
```

### Running the Project

Run the web scraper:

```bash
python scrape.py
```

This generates `microscopy_raw.csv`.

Next, run the data cleaning and validation script:

```bash
python clean_data.py
```

This generates `microscopy_cleaned.csv` and displays
summary statistics and validation results.

An internet connection is required for web scraping.


## Development Roadmap

- Phase 1: Web scraping and data cleaning
- Phase 2: Database development
- Phase 3: Interactive dashboard

## Phase 1 Results

The scraper successfully collected 217 microscopy
dataset records from the Image Data Resource.

### Data Validation

- Original dataset: 217 rows and 6 columns
- Final dataset: 217 rows and 10 columns
- Duplicate records: 0
- Missing values in retained columns: 0
- Negative values in counts and sizes: 0

### Key Findings

- Total reported images: 14,084,893
- Median dataset size: 0.13 TB
- Potential time-series datasets: 41
- Largest dataset: Human Protein Atlas (159.39 TB)

### Technical Challenges

During development, I encountered browser session
errors, stale element references, indentation
errors, and virtual environment conflicts.

I improved extraction efficiency by retrieving
the table in a single browser operation.

### Research Limitations

The collected information represents dataset
metadata rather than individual microscopy images.
Image dimensions are reported averages, and
dataset sizes may be rounded.

### Data Source

Image Data Resource (IDR)
https://idr.openmicroscopy.org/about/studies.html

## Phase 3: SQLite Database Integration

The cleaned microscopy dataset is imported into a SQLite
database for structured storage and future analysis.

### Database Details

- Database: `microscopy.db`
- Table: `microscopy_datasets`
- Source: `microscopy_cleaned.csv`

### Run the Data Pipeline

1. Run `python clean_data.py` to clean and transform the data.
2. Run `python database.py` to import the cleaned data into SQLite.

The database script verifies the number of imported records
and replaces the existing table to prevent duplicate imports.

## Author

Erin Moore | Rinnyssance
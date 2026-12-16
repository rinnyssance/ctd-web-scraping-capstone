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

## Author

Erin Moore | Rinnyssance
# Microscopy Resource Explorer

A Streamlit dashboard for exploring publicly available microscopy dataset
metadata from Image Data Resource (IDR), stored in SQLite.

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

- Python 3.12 (the version used for verification)
- Google Chrome (only needed to refresh the source data)
- Git

### Installation

Clone the repository:

```bash
git clone --branch codex/assignment11-capstone-review https://github.com/rinnyssance/ctd-web-scraping-capstone.git
cd ctd-web-scraping-capstone
```

Install the required Python packages:

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux (use this instead of the Windows command):
# source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Reproduce the Database and Launch the Dashboard

Run these commands from the repository folder. The committed raw CSV
provides a reproducible snapshot; scraping again is not required.

```bash
python clean_data.py
python database.py
streamlit run dashboard.py
```

Open http://localhost:8501 in your browser. Keep the terminal running;
press Ctrl+C to stop the app. SQLite is included with Python.
`microscopy.db` is generated locally and is intentionally not committed.
Running `database.py` again replaces the table instead of duplicating rows.

Use the **Reported time points** dropdown to filter all three charts and the
metadata table. Hover over chart marks to see dataset details.
The charts show the ten largest datasets by storage, the ten datasets with
the most images, and reported image count versus storage.

If PowerShell blocks activation, you can use
`.venv\Scripts\python.exe -m pip install -r requirements.txt` and run
the scripts through that same Python executable; launch with
`.venv\Scripts\python.exe -m streamlit run dashboard.py`.

### Refresh the Source Data (Optional)

To collect a fresh snapshot, install Google Chrome and run the web scraper:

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

An internet connection is required for package installation and web scraping.
Chrome and ChromeDriver are only needed to refresh the source data.
A fresh scrape may differ from the committed snapshot; run both pipeline
scripts again afterward.


## Development Roadmap

- Phase 1: Web scraping
- Phase 2: Data cleaning and transformation
- Phase 3: SQLite integration
- Phase 4: Interactive Streamlit dashboard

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
- Dataset records with multiple reported time points (T > 1): 41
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

## Dashboard Screenshot

![Microscopy Resource Explorer running from the SQLite database](docs/dashboard.png)

The screenshot shows the committed metadata snapshot with all datasets selected.

## Verification

```bash
python -m unittest discover -s tests -v
```

Verified with Python 3.12 on a GitHub-hosted Ubuntu runner.
The application was also launched using `streamlit run dashboard.py` and
checked in Chromium, including the dropdown and all three rendered charts.
The screenshot above was captured from that running application.

These checks rebuild the database from the committed raw CSV in a temporary
folder, check repeatable imports, run the dashboard through Streamlit AppTest,
and check that changing the time-point filter updates all three charts.
The snapshot contains 217 records: 176 with T = 1 and 41 with T > 1.
This is metadata exploration, not biological measurement or time-series analysis.

## Author

Erin Moore | Rinnyssance
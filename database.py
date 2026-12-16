import sqlite3
import pandas as pd

# Load the cleaned dataset
df = pd.read_csv("microscopy_cleaned.csv")

# Connect to the SQLite database
conn = sqlite3.connect("microscopy.db")

try:
    # Import cleaned data into a SQL table
    df.to_sql(
        "microscopy_datasets",
        conn,
        if_exists="replace",
        index=False
    )

    # Verify imported records
    result = conn.execute(
        "SELECT COUNT(*) FROM microscopy_datasets"
    ).fetchone()

    print("Records imported:", result[0])
    print("Database created successfully.")

finally:
    conn.close()
# Microscopy Resource Explorer
# Phase 2: Data cleaning and validation

import pandas as pd

# Load the raw dataset
df = pd.read_csv("microscopy_raw.csv")

# Inspect the dataset
print("Original shape:", df.shape)

# Check column data types
print("\nData types:")
print(df.dtypes)

# Check for missing values
print("\nMissing values:")
print(df.isnull().sum())

# Check for duplicate records
print("\nDuplicate rows:")
print(df.duplicated().sum())

# Check for duplicate study identifiers
print("\nDuplicate study identifiers:")
print(df["study_id"].duplicated().sum())

# Preview the dataset
print("\nDataset preview:")
print(df.head())

# Remove the completely empty column
df = df.drop(columns=["extra"])

# Remove unnecessary whitespace
df["study_id"] = df["study_id"].str.strip()
df["image_dimensions"] = df["image_dimensions"].str.strip()

# Remove duplicate records, if any
df = df.drop_duplicates()

# Check for negative numeric values
numeric_columns = [
    "image_count",
    "plane_count",
    "size_tb"
]

print("\nNegative values:")
print((df[numeric_columns] < 0).sum())

# Export the cleaned dataset
df.to_csv("microscopy_cleaned.csv", index=False)

# Confirm final results
print("\nCleaned dataset shape:", df.shape)
print("Cleaned dataset saved successfully.")

# Separate the five image dimensions
dimensions = df["image_dimensions"].str.split(
    r"\s*x\s*", expand=True
)

# Assign dimension names
dimensions.columns = [
    "dimension_x",
    "dimension_y",
    "dimension_z",
    "dimension_c",
    "dimension_t"
]

# Convert dimensions into numeric values
dimensions = dimensions.apply(
    pd.to_numeric, errors="coerce"
)

# Combine dimensions with the original dataset
df = pd.concat([df, dimensions], axis=1)

# Validate the new columns
print("\nMissing dimension values:")
print(dimensions.isnull().sum())

# Save the updated dataset
df.to_csv("microscopy_cleaned.csv", index=False)

print("\nFinal dataset shape:", df.shape)
print(df.head())

# Generate summary statistics
print("\nDataset summary:")
print(df.describe())

# Calculate total image count
print("\nTotal images:")
print(df["image_count"].sum())

# Identify the five largest datasets by storage size
print("\nFive largest datasets:")
print(
    df.nlargest(5, "size_tb")[
        ["study_id", "size_tb"]
    ]
)

# Identify datasets with multiple time points
multiple_time_points = df[df["dimension_t"] > 1]

print("\nDataset records with multiple reported time points:")
print(len(multiple_time_points))
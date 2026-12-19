"""
Healthcare data cleaning (portfolio/practice project).

Notebook-style script: each section is labeled so it can be copied
cell-by-cell into a Jupyter notebook if preferred.

Input : data/sample_messy_healthcare.csv  (synthetic practice data only)
Output: cleaned_healthcare_data.csv

Never use real patient data in a public portfolio project.
"""

from pathlib import Path

import pandas as pd

# %% 1. Load and inspect
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_PATH = BASE_DIR / "data" / "sample_messy_healthcare.csv"
OUTPUT_PATH = BASE_DIR / "cleaned_healthcare_data.csv"

df = pd.read_csv(INPUT_PATH)
print(f"Loaded {len(df)} rows and {len(df.columns)} columns")
print("Columns:", list(df.columns))
print("Missing values before cleaning:")
print(df.isna().sum())

# %% 2. Standardize column names
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(" ", "_", regex=False)
)

# %% 3. Trim text fields
text_columns = df.select_dtypes(include="object").columns
for column in text_columns:
    df[column] = df[column].astype("string").str.strip()

# %% 4. Normalize appointment status categories
STATUS_MAP = {
    "completed": "Completed",
    "complete": "Completed",
    "done": "Completed",
    "no-show": "No-Show",
    "no show": "No-Show",
    "noshow": "No-Show",
    "cancelled": "Cancelled",
    "canceled": "Cancelled",
    "cancel": "Cancelled",
}
if "status" in df.columns:
    df["status"] = df["status"].str.lower().map(STATUS_MAP).fillna(df["status"])

# %% 5. Parse dates consistently
if "appointment_date" in df.columns:
    df["appointment_date"] = pd.to_datetime(
        df["appointment_date"], errors="coerce", format="mixed"
    )
    bad_dates = df["appointment_date"].isna().sum()
    print(f"Rows with unparseable appointment_date: {bad_dates}")

# %% 6. Handle duplicates
before = len(df)
df = df.drop_duplicates()
print(f"Removed {before - len(df)} exact duplicate rows")

# %% 7. Drop rows missing critical fields
critical = [c for c in ["appointment_id", "appointment_date"] if c in df.columns]
before = len(df)
df = df.dropna(subset=critical)
print(f"Removed {before - len(df)} rows missing critical fields: {critical}")

# %% 8. Validate output
required = {"appointment_id", "appointment_date", "status"}
missing_columns = required - set(df.columns)
assert not missing_columns, f"Missing required columns: {missing_columns}"

allowed_statuses = {"Completed", "No-Show", "Cancelled"}
invalid = set(df["status"].dropna().unique()) - allowed_statuses
assert not invalid, f"Invalid status values found: {invalid}"

print("Validation passed")
print(df["status"].value_counts(dropna=False))

# %% 9. Save cleaned data
df.to_csv(OUTPUT_PATH, index=False, date_format="%Y-%m-%d")
print(f"Saved {len(df)} cleaned rows to {OUTPUT_PATH}")

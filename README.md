# Python Healthcare Data Cleaning

A practice/portfolio project by **Naveen Kurapati** showing a reproducible Python/pandas workflow for cleaning messy healthcare CSV data before analysis or reporting.

> Note: This is a learning/portfolio project. The sample data in `data/` is synthetic and invented for practice. It contains no real patient information and does not represent work for any employer or health system.

## Skills demonstrated

- Python and pandas
- Data quality checks and profiling
- Standardizing dates, categories, and text fields
- Handling missing values and duplicates
- Validating cleaned output before analysis

## Project structure

```text
python-healthcare-data-cleaning/
├── data/
│   └── sample_messy_healthcare.csv   # small synthetic practice file
├── src/
│   └── clean_healthcare_data.py      # notebook-style cleaning script
└── README.md
```

## Cleaning steps

The script in [`src/clean_healthcare_data.py`](src/clean_healthcare_data.py) is organized in notebook-style sections:

1. **Load and inspect** — read the CSV, print shape, columns, dtypes, and missing-value counts.
2. **Standardize column names** — lowercase, trim spaces, and replace spaces with underscores.
3. **Trim text fields** — remove extra whitespace from department, status, and provider fields.
4. **Normalize categories** — map variants such as `completed`, `COMPLETE`, and `Done` to one value (`Completed`); do the same for no-show/cancelled statuses.
5. **Parse dates** — convert mixed date formats to a consistent `YYYY-MM-DD` date and flag unparseable dates.
6. **Handle duplicates** — drop exact duplicate rows and report how many were removed.
7. **Check missing values** — report missing counts by column; drop rows missing critical fields such as appointment ID or appointment date.
8. **Validate output** — assert required columns exist, statuses are in the allowed list, and dates parsed successfully.
9. **Save cleaned data** — write `cleaned_healthcare_data.csv` for use in Excel, SQL, or Power BI.

## How to run

```bash
pip install pandas
python src/clean_healthcare_data.py
```

By default the script reads `data/sample_messy_healthcare.csv` and writes `cleaned_healthcare_data.csv` in the project root. Review the printed data-quality summary before using the output.

## What I practiced

Treating data cleaning as an auditable process: document each rule, count what changed, validate the result, and never publish real patient data in a public portfolio.

## Connect

- GitHub: https://github.com/naveen-kurapati-healthit
- LinkedIn: https://www.linkedin.com/in/naveen-kurapati-healthit/

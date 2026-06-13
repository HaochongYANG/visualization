# Assignment 3: Final Project

This folder contains a raw-data workflow for the Data Visualization final project.

## Dataset

City of Toronto Open Data — Library Card Registrations  
Dataset link: https://open.toronto.ca/dataset/library-card-registrations/

The raw CSV is stored in:

`data/tpl-card-registrations-annual-by-branch.csv`

## Files

- `assignment_3_code.py`: complete Python code used to clean and aggregate the raw data, create Visualization 1, and export summary CSVs.
- `visualization_1_python_annual_registrations.png`: Python line chart of total registrations by year.
- `visualization_1_python_annual_registrations.md`: written explanation for Visualization 1.
- `excel_top_branch_codes_chart.xlsx`: Excel-compatible workbook containing the second visualization.
- `visualization_2_excel_top_branch_codes.png`: rendered image of the Excel workbook chart.
- `visualization_2_excel_top_branch_codes.md`: written explanation for Visualization 2.
- `data/annual_registration_summary.csv`: summary table generated from raw data.
- `data/top10_branch_codes_latest_year.csv`: top 10 branch-code summary used for the Excel chart.

## Reproducibility

Run the Python script from this folder:

```bash
python assignment_3_code.py
```

The script reads the raw CSV from the `data/` folder and regenerates the Python figure and summary CSVs.

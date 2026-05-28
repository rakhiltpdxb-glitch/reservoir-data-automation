# Reservoir Data Automation

This project offers a practical Python automation solution designed to streamline the process of cleaning, validating, and generating reports for reservoir gauge data collected from field operations. It's built to handle the common challenges associated with raw field data, transforming it into reliable insights.

It showcases a robust approach to practical scripting, efficient data processing, rigorous validation, comprehensive logging, flexible configuration management, and fully automated report generation.

## Problem Statement

Raw field gauge data often arrives in CSV format, frequently plagued by issues like missing values, inconsistent timestamps, duplicate records, and erroneous pressure or temperature readings. Manually sifting through this can be a real headache.

Traditional manual cleanup is not only time-consuming but also prone to human error. This utility steps in to automate the entire workflow, delivering impeccably clean output files ready for insightful reporting and deeper analysis.

## What It Does (Key Features)

- Reads raw gauge CSV files
- Standardizes column names
- Combines date and time into a timestamp
- Removes duplicate records
- Validates pressure, temperature, and depth values
- Generates cleaned CSV output
- Generates Excel report output
- Creates a JSON summary report
- Supports YAML-based configuration
- Includes unit tests

## The Tools We Used (Tech Stack)

- Python
- Pandas
- PyYAML
- OpenPyXL
- Pytest

## How It's Organized (Project Structure)

```text
reservoir-data-automation/
├── config/
│   └── settings.yaml
├── data/
│   └── raw_gauge_sample.csv
├── output/
│   └── .gitkeep
├── src/
│   └── reservoir_automation/
│       ├── __init__.py
│       ├── cli.py
│       ├── processor.py
│       ├── report.py
│       └── validators.py
├── tests/
│   └── test_processor.py
├── requirements.txt
└── README.md
```

## Getting Started (Installation)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## How to Use It

```bash
python -m src.reservoir_automation.cli   --input data/raw_gauge_sample.csv   --config config/settings.yaml   --output output
```

## What You Get (Output Files)

The command generates:

- `cleaned_gauge_data.csv`
- `cleaned_gauge_data.xlsx`
- `processing_summary.json`

## Testing It Out

```bash
pytest
```

## Skills You'll See in Action

- Python automation
- Data cleaning
- Validation logic
- CLI tool development
- Logging and structured output
- Test-driven project structure

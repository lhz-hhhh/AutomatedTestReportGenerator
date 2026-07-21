# Automated Test Report Generator
## Project Overview

This project is a Python-based automated test report generator. It reads test results from a CSV file, analyzes the data, generates a summary chart, and automatically creates a PDF report.

## Features

- Read test data from CSV files
- Validate input files and required columns
- Calculate pass/fail statistics
- Generate a pass/fail bar chart
- Generate a PDF report automatically
- Display failed test details in a formatted table
- Handle invalid or empty input files

## Technologies Used

- Python
- pandas
- matplotlib
- ReportLab

## Project Structure

```text
AutomatedTestReportGenerator/
├── data/
│   ├── test_data.csv
│   ├── all_pass.csv
│   ├── empty_data.csv
│   └── missing_column.csv
├── output/
│   ├── sample_report.pdf
│   ├── sample_report2.pdf
│   └── pass_fail_chart.png
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation

Clone this repository:

```bash
git clone https://github.com/lhz-hhhh/AutomatedTestReportGenerator.git
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

## How to Run

Run the program:

```bash
python main.py
```

Then enter:

- The path to the CSV file
- The name of the output PDF report

## Future Improvements

Possible future enhancements include:

- Support additional test result formats (Excel, JSON)
- Add pie charts and more visualization options
- Generate reports with company logos and custom templates
- Export reports automatically to email
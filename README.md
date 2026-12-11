# 📊 Week 3: Sales Data Analysis

> *Developers Arena Python Internship — Introduction to Data Analysis with `pandas`*

## Overview
Analyzes `sales_data.csv` (100 sales transactions) using Python and `pandas` to clean data, calculate core revenue metrics, identify top-performing products/regions, and generate `analysis_report.md`.

## Files
- `sales_analysis.py` — Data loading, exploration, cleaning, analysis, and report generation
- `sales_data.csv` — Sales dataset (100 rows, 7 columns)
- `analysis_report.md` — Generated sales summary report
- `requirements.txt` — Python dependencies (`pandas`)

## Quick Start
```bash
cd sales-data-analysis
pip install -r requirements.txt
python sales_analysis.py
```

## 5-Day Workflow
| Day | Step | Function |
| :--- | :--- | :--- |
| Day 1 | Load CSV & preview rows | `load_data()` |
| Day 2 | Inspect shape, dtypes, stats | `explore_data()` |
| Day 3 | Clean duplicates & missing values | `clean_data()` |
| Day 4 | Compute metrics & breakdowns | `analyze_sales()` |
| Day 5 | Print summary & write report | `display_console_report()`, `generate_markdown_report()` |

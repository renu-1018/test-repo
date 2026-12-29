# Croma Omnichannel Sales Analysis

## Project Overview

This project analyzes six weeks of Croma sales data from three channels: Website, App and Marketplace.

The project includes data cleaning, validation, database creation, SQL analysis, result generation, AI-generated note auditing and data visualization.

## Business Objective

To compare channel performance using:

- Total net revenue
- Net revenue per active week
- Net revenue per order

The analysis also identifies data-quality issues and checks whether business claims are supported by the data.

## Tools and Technologies

- Python
- Pandas
- SQLite
- SQL
- Matplotlib
- VS Code

## Project Structure

```text
test_folder/
|
|-- ai/
|   |-- note_audit.md
|   |-- note_draft.txt
|   |-- prompt.txt
|
|-- data/                 # Input CSV files (not included in GitHub)
|-- database/             # Local SQLite database (not included)
|-- out/                  # Cleaned data and validation reports
|-- results/              # Analysis results
|-- sql/
|   |-- export_results.py
|   |-- queries.sql
|-- visualizations/       # Generated charts
|
|-- pipeline.py
|-- create_database.py
|-- import_data.py
|-- verify_database.py
|-- run_queries.py
|-- queries.sql
|-- build_results.py
|-- draft_note.py
|-- visualizations.py
|-- verify_files.py
|-- check_tables.py
|-- results.json
|-- requirements.txt
|-- FRAMING.md
|-- DASHBOARD.md
|-- DECISIONS.md
|-- MEMO.md
|-- AI_LOG.md
|-- README.md
```

## Installation

Install Python 3 and clone this repository.

Install the required packages:

```bash
pip install -r requirements.txt
```

Place the required 18 weekly sales CSV files, `products.csv` and `city_map.csv` inside the `data/` folder.

The input data is not included in this repository.

## Run the Project

Run these commands from the project root folder in this order:

```bash
python pipeline.py
python create_database.py
python import_data.py
python verify_database.py
python run_queries.py
python sql/export_results.py
python build_results.py
python draft_note.py
python visualizations.py
```

The default AI note mode is fake mode and does not require an API key.

The optional `verify_files.py` script checks source CSV checksums. Run it only when the original input files and expected checksums are available.

## Key Results

- Rows received: 174,175
- Rows kept: 138,066
- Rows rejected: 36,109
- App net revenue: INR 971,464,975
- Website net revenue: INR 934,135,705
- Marketplace net revenue: INR 524,052,699

The app leads in total net revenue, the website leads in net revenue per active week, and the marketplace leads in net revenue per order.

## SQL Analysis

The project includes SQL queries using:

- SELECT and aggregate functions
- GROUP BY and HAVING
- JOIN
- Common
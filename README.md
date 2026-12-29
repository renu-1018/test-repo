# Croma Omnichannel Sales Analysis

## Project Overview
This project analyzes Croma sales data from multiple sales channels.
It includes data cleaning, database creation, SQL analysis, and data visualization.

## Project Stages

1. Data Cleaning and Processing using Python
2. Database Creation using SQLite
3. Sales Analysis using SQL
4. Data Visualization using Matplotlib

## Tools and Technologies
- Python
- SQL
- SQLite
- Pandas
- Matplotlib
- VS Code

## Key Analysis
- Total sales records
- Total quantity sold
- Gross revenue
- Total discount
- Net revenue
- Top 10 products
- City-wise sales
- Payment mode analysis

## Visualizations
Four charts are generated:
- Top 10 Products by Revenue
- City-wise Sales Analysis
- Revenue vs Discount Analysis
- Payment Mode Analysis

## Project Structure
- data/
- database/
- out/
- results/
- sql/
- visualizations/
- pipeline.py
- create_database.py
- run_queries.py
- visualizations.py
## How to Run the Project

### 1. Clone the Repository
```bash
git clone https://github.com/renu-1018/test-repo.git
cd test-repo
```

### 2. Install Required Libraries
```bash
pip install -r requirements.txt
```

### 3. Run the Data Cleaning Pipeline
```bash
python pipeline.py
```

### 4. Create the Database
```bash
python create_database.py
```

### 5. Import Data into SQLite
```bash
python import_data.py
```

### 6. Verify the Database
```bash
python verify_database.py
```

### 7. Run SQL Analysis
```bash
python run_queries.py
```

### 8. Export Analysis Results
```bash
python export_results.py
```

### 9. Generate Visualizations
```bash
python visualizations.py
```

The generated charts will be saved in the `visualizations/` folder.

**Note:** Run all commands from the project root directory. The CSV files must be available in the `data/` folder.
## Author
Renuga M
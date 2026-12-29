\# AI Usage Log



\## 1. Tools Used

\- ChatGPT: Used for Python pipeline debugging, SQL query improvements, checking project calculations, reviewing the AI-generated sales note, and preparing project documentation.



\## 2. Chat Logs



\### Log 1 – Python Data Pipeline

\*\*Stage:\*\* Data cleaning and validation.



\*\*Prompt:\*\* Help me build and debug a Python pipeline to combine six weeks of Croma sales CSV files from web, app and marketplace sources. Follow the specified rejection rules, preserve source order, and generate clean data and reconciliation reports.



\*\*AI reply:\*\* Provided Python code guidance for reading CSV files, validating headers and fields, applying rejection priorities, normalizing data, and generating output reports.



\*\*Review and changes:\*\* Ran the pipeline and checked received, kept and rejected row totals. Corrected issues and verified source-week reconciliation.



\### Log 2 – SQL Analysis

\*\*Stage:\*\* Database and sales analysis.



\*\*Prompt:\*\* Help me create SQL queries to analyse Croma sales by source, product category, city and payment method. Include GROUP BY, HAVING, a CTE and a JOIN row-count check.



\*\*AI reply:\*\* Provided SQL query guidance and explanations.



\*\*Review and changes:\*\* Ran the queries and checked the outputs against results.json. Confirmed that the active-product join retained 138,066 rows, matching the kept sales rows.



\### Log 3 – AI Note Audit

\*\*Stage:\*\* AI-generated business note review.



\*\*Prompt:\*\* Check the eight claims in the generated weekly sales note against the actual project results. Identify incorrect numbers, unsupported claims and conclusions that cannot be established.



\*\*AI reply:\*\* Helped compare the note with the project figures and prepare an audit.



\*\*Review and changes:\*\* Corrected the row counts, discount-rate comparison and channel rankings. Marked the marketplace trend as cannot tell because marketplace exports for weeks 4–6 failed header validation.



\## 3. One Catch

The generated sales note contained incorrect row counts and unsupported business claims. I found these by comparing the note with results.json and the SQL outputs. I corrected the audit and documented the limitations before using the figures for decisions.


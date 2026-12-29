\# Project Framing



\## Business Question



Across six weeks of Croma's website, app and marketplace sales exports, which channel performs best by total net revenue, net revenue per active week and net revenue per order, after applying consistent data-quality rules?



\## Metric Definitions



\- \*\*Received rows:\*\* All sales rows read from the source CSV files.

\- \*\*Kept rows:\*\* Rows that pass all validation checks and are not duplicates.

\- \*\*Rejected rows:\*\* Rows excluded by the first applicable rejection rule.

\- \*\*Gross revenue:\*\* Quantity multiplied by unit price.

\- \*\*Net revenue:\*\* Gross revenue minus discount.

\- \*\*Orders:\*\* Distinct order IDs within each source.

\- \*\*Active weeks:\*\* Weeks with at least one kept row for that source.

\- \*\*Discount rate:\*\* Total discount divided by total gross revenue, multiplied by 100.

\- \*\*Net revenue per order:\*\* Net revenue divided by distinct orders.

\- \*\*Net revenue per active week:\*\* Net revenue divided by active weeks.



\## Data Limitations



Marketplace exports for weeks 4–6 failed header validation. Therefore, marketplace performance after week 3 cannot be established from the kept rows. The analysis describes validated data and does not prove why revenue or customer behaviour changed.


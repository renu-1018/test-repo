\# Weekly Sales Memo



\*\*To:\*\* Meera Iyer, Head of Omnichannel Finance  

\*\*Subject:\*\* Six-week Croma omnichannel sales analysis



\## Decision:

The pipeline can replace the manual sales merge for validated exports, and the website should receive the first budget review based on its highest net revenue per active week.



\## Evidence:

\- The pipeline received 174,175 rows, kept 138,066 and rejected 36,109.

\- The app generated the highest total net revenue at ₹971,464,975 (₹97.15 crore), while the website led net revenue per active week at ₹186,827,141.

\- Marketplace had the highest net revenue per order at ₹37,156, compared with website at ₹26,591 and app at ₹19,623.



\## What I rejected:

The claim that the website had the highest total net revenue is incorrect. The app led total net revenue. Marketplace led net revenue per order, while the website led net revenue per active week.



\## Next Monday:

The pipeline should validate each incoming file's headers and contents. Empty files and changed headers should be logged and flagged for review. It must not guess column renames. Reconciliation totals should be checked before reporting results.



\## Biggest risk:

Changed marketplace export headers caused weeks 4–6 to be rejected. The first-week check should compare incoming headers with the expected schema and review rejection counts before using the results.



\## Which number should we not trust, and what check is needed?

Do not trust the marketplace trend after week 3. Obtain corrected exports for weeks 4–6, validate their headers and rerun the pipeline.



\## If app\_resend rows were kept, by how many INR crore would app net revenue be overstated?

The app net revenue would be overstated by ₹13.61 crore.



\## What cannot the data tell us?

The data cannot prove that discounts caused higher sales or establish the marketplace revenue trend after week 3.


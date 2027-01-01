\# Business Decisions and Claim Verdicts



\## 1. Marketing: The app is our biggest channel



\*\*Verdict: Rejected\*\*



The app has the highest total net revenue at ₹971,464,975 (₹97.15 crore). However, the website earns more net revenue per active week.



\- App: ₹161,910,829 per active week

\- Website: ₹186,827,141 per active week

\- Marketplace: ₹174,684,233 per active week



The app leads in total net revenue, but not in revenue per active week.



\## 2. Merchandising: App orders are worth the most



\*\*Verdict: Rejected\*\*



Marketplace has the highest net revenue per order.



\- Marketplace: ₹37,156

\- Website: ₹26,591

\- App: ₹19,623



Therefore, app orders are not the most valuable by average net revenue per order.



\## 3. Finance: Marketplace revenue fell after week 3



\*\*Verdict: Cannot tell\*\*



Marketplace exports for weeks 4, 5 and 6 failed header validation. Their rows were rejected, so there is insufficient kept data to establish whether marketplace revenue fell after week 3.



\## Why the rankings differ



The channel ranking changes depending on the metric:



\- \*\*Total net revenue:\*\* App leads.

\- \*\*Net revenue per active week:\*\* Website leads.

\- \*\*Net revenue per order:\*\* Marketplace leads.



These metrics answer different business questions. Budget decisions should not rely on total revenue alone.



\## Additional data-quality findings



\- Total rows received: 174,175

\- Rows kept: 138,066

\- Rows rejected: 36,109

\- App week 3 resend duplicates: 9,809 rows, worth ₹136,102,723.

\- Marketplace alias what-if: 21,576 additional rows, worth ₹582,894,923, if the alternate header is validated and accepted.



The alias what-if is a scenario, not part of the main validated results.

\## Assumptions and Decisions



1\. Only validated and kept sales rows are included in the main revenue calculations.

2\. Revenue means net revenue after discounts.

3\. Active weeks are weeks with valid sales records for that channel.

4\. Net revenue per active week is calculated as total net revenue divided by active weeks.

5\. Net revenue per order is calculated as total net revenue divided by distinct orders.

6\. Rejected records are excluded from the main analysis.

7\. App resend duplicates and Marketplace alias rows are treated as separate what-if scenarios, not added to the validated results.

8\. Marketplace performance after week 3 cannot be confirmed because weeks 4-6 failed header validation.

9\. Business decisions should compare total revenue, revenue per active week and revenue per order rather than relying on one metric alone.

10\. Marketplace weeks 4, 5 and 6 were rejected due to reason 1 – HEADER\_MISMATCH. We will request corrected files instead of manually changing the headers.



11\. The empty Web week 4 file was not treated as zero sales. We will request a resend from the source team.


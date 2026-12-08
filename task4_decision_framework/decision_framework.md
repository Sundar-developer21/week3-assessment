# Task 4 – Solution Decision Framework

## 1. Decision Framework Table

| Business Problem | Input Type | Output Type | Constraints (Latency, Cost, Explainability) | Recommended Tool / Approach | Human Review | Where AI Should NOT Be Used |
|---|---|---|---|---|---|---|
| GST calculation on invoices | Invoice line items, taxable amount, GST rate, customer location | GST amount, tax breakdown, invoice total | Low latency; low operating cost; fully explainable and exact calculations | Rule-based calculation using verified GST rules and deterministic formulas | Review tax classifications, exceptions and unusual invoices | Do not use an LLM to calculate final GST amounts |
| Current leave balance of an employee | Employee ID, leave records, approved and pending leave requests | Available leave balance | Very low latency; low cost; result must be traceable to live records | SQL database query and deterministic business logic | HR reviews corrections and policy exceptions | Do not use an LLM to invent or estimate leave balances |
| Ranking resumes for a role | Resume text, job description, required skills and experience | Ranked shortlist with matching reasons | Moderate latency; controlled processing cost; explainable criteria, privacy and fairness | Structured criteria-based scoring with NLP-assisted skill extraction | Recruiter reviews every shortlist and makes all hiring decisions | Do not allow AI to autonomously reject candidates or make hiring decisions |
| Answering questions from a 60-page contract | Contract PDF, user question | Answer with relevant clauses and page references | Low-to-moderate latency; controlled retrieval/API cost; citations and traceability required | RAG: document extraction, chunking, embeddings, vector search and LLM answer generation | Legal team verifies important answers and contractual interpretations | Do not let the LLM invent clauses or provide final legal decisions |
| Forecasting next month's sales | Historical sales, dates, products, seasonal and business factors | Monthly sales forecast and uncertainty range | Batch processing is acceptable; moderate model cost; explainable assumptions and backtesting required | Time-series forecasting model with historical backtesting | Sales manager reviews assumptions and unusual market changes | Do not use an LLM alone to calculate numerical sales forecasts |

## 2. Key Decision Principles

1. Use deterministic code for calculations that require exact results.
2. Use database queries for current employee records and balances.
3. Use AI-assisted extraction for unstructured documents such as resumes, with fairness controls.
4. Use RAG for answering questions from long documents with traceable references.
5. Use statistical or time-series models for numerical forecasting.
6. Require human review for high-impact decisions.

## 3. Conclusion

Choose technology based on input data, required output, accuracy, latency, cost, explainability and risk. AI is useful for language understanding and unstructured data, but it should not replace deterministic calculations, trusted database records or accountable human decisions.

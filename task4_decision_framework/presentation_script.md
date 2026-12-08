
# Task 4 – 3-Minute Presentation Script

## Introduction

Good morning everyone.

Today, I am presenting a solution decision framework and a technical proposal for a contract question-answering system.

The objective is to select the right technology based on the business problem, input data, output requirements, cost, latency, accuracy and explainability.

## Solution Decision Framework

I evaluated five business problems.

First, GST calculation on invoices. I recommend rule-based calculations because financial calculations require exact and consistent results.

Second, checking an employee's current leave balance. I recommend SQL database queries and business logic because the information must be accurate and up to date.

Third, ranking resumes. I recommend structured scoring with AI-assisted skill extraction. However, a recruiter must review the results to reduce unfair decisions.

Fourth, answering questions from a 60-page contract. I recommend Retrieval-Augmented Generation, also known as RAG, because it can retrieve relevant clauses and generate answers with page references.

Fifth, forecasting next month's sales. I recommend a time-series forecasting model using historical sales data, followed by human review.

## Contract Q&A Technical Proposal

For the contract Q&A system, the proposed architecture includes PDF text extraction, document chunking, embeddings, vector search and an LLM.

When a user asks a question, the system retrieves relevant contract sections and generates an answer based on those sections.

The answer should include page references. If the document does not contain sufficient information, the system should say that it cannot find the answer.

The estimated development time is five working days for a basic prototype.

The evaluation targets are at least 90% retrieval Recall@3, 90% answer correctness and 95% citation accuracy.

## Why Not Just Ask ChatGPT?

ChatGPT is useful for general questions, but a dedicated RAG system provides controlled document retrieval, page-level references, access control and measurable evaluation.

It also helps reduce unsupported answers by grounding responses in the actual contract.

However, RAG does not guarantee correctness. Important legal interpretations must still be reviewed by legal professionals.

## Conclusion

The main lesson is that AI is not the right solution for every problem.

We should choose technology based on business requirements, data quality, risk and measurable results.

Thank you.

# Technical Proposal: Contract Question-Answering System

## Problem and Recommendation
The company needs reliable answers to employee and business questions from a 60-page contract. Manual searching is slow and can miss clauses. Build a Retrieval-Augmented Generation (RAG) prototype that grounds each answer in contract text and provides page/ clause references.

## Approach
1. Extract text, page numbers, clause headings and metadata from the searchable PDF.
2. Split text into overlapping chunks so clauses retain context.
3. Create sentence-transformer embeddings and store them with metadata in a vector database.
4. Embed each question and retrieve the top relevant chunks using cosine similarity.
5. Give retrieved evidence to an LLM to draft a concise answer with page and clause citations.
6. If evidence is missing or weak, abstain and say the contract does not support an answer.

## Data and Security Requirements
- Searchable source PDF; extracted text with page numbers, clause IDs and section metadata.
- Representative questions and at least 50 legal-expert-verified reference answers.
- Secure storage, role-based access, encrypted data handling and restricted access to confidential contracts.

## Evaluation Targets
Evaluate at least 50 questions reviewed by legal experts.

| Metric | Target |
|---|---:|
| Retrieval Recall@3 | ≥ 90% |
| Answer correctness | ≥ 90% |
| Citation accuracy | ≥ 95% |
| Unsupported answer rate | < 5% |

## Estimated Build Time
**5 working days for one developer**, assuming one searchable contract and access to required infrastructure: PDF extraction (1 day), chunking/embeddings (1 day), vector search (1 day), LLM integration (1 day), testing/evaluation (1 day).

## Trade-offs, Risks and Human Review
RAG speeds up clause discovery and provides traceable references, but poor PDF extraction or retrieval can omit context. LLMs may still generate unsupported statements, and model calls add cost. Confidentiality requires access controls. Every answer must cite evidence and abstain when evidence is insufficient. Legal professionals must verify important interpretations and consequential decisions. This tool assists legal work; it does not replace legal advice.

## Conclusion
A RAG prototype is preferable to an unrestricted chatbot because retrieval is limited to the contract, citations can be checked and performance can be measured. Proceed to production only after evaluation targets and security controls are met.

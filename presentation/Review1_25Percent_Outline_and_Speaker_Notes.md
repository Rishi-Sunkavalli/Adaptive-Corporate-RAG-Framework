# Adaptive Corporate RAG Framework
## Project Progress Review 1 (25% Completion Milestone)
### Guide Presentation Outline & Detailed Speaker Notes

- **Candidate Name:** Rishi Sunkavalli
- **Candidate Email:** [sunkavallirshi@gmail.com](mailto:sunkavallirshi@gmail.com)
- **Review Stage:** Progress Review 1 (25% Completion Milestone)
- **Target Audience:** Internal Project Guide, Faculty Supervisor, & Academic Review Panel
- **Repository:** [Adaptive-Corporate-RAG-Framework](https://github.com/Rishi-Sunkavalli/Adaptive-Corporate-RAG-Framework)
- **Presentation File:** [`presentation/Adaptive_Corporate_RAG_25Percent_Review_Presentation.pptx`](file:///Users/satyam/Desktop/rishi%20project/presentation/Adaptive_Corporate_RAG_25Percent_Review_Presentation.pptx) (6 Focused Slides, 16:9 Widescreen)

---

## Executive Summary of the 25% Review Deck

This 6-slide presentation summarizes Stage 1 (initial 25% progress) cleanly for the guide:
1. **Slide 1: Title Slide (25% Milestone)** — Project title, candidate metadata, repository link, and Review 1 scope.
2. **Slide 2: Problem Statement & Motivation** — Fixed-K retrieval failure (dilution vs starvation), enterprise silos/security risks, and token/latency inefficiency.
3. **Slide 3: Proposed Adaptive Approach & Planned Architecture** — Pre-retrieval RBAC masking, Query-Aware State Analyzer, LinUCB Contextual Bandit Controller, and Dual-Stage Hybrid RRF + Reward loop.
4. **Slide 4: Work Completed So Far (~25% Milestone)** — Literature survey & gap identification, 5-department multi-format dataset construction, unified ingestion parser (`src/ingestion/parser.py`), and RBAC role matrix + 50-query QA schema.
5. **Slide 5: Completed Enterprise Corpus Summary** — Breakdown of all 5 departments, 14 master policies, 52 structured clauses, 7 file formats, and RBAC access levels.
6. **Slide 6: Remaining Work & Execution Plan (25% to 100%)** — Stage 2 (Chunking & Hybrid Baseline), Stage 3 (LinUCB Bandit & Reward Tuning), and Stage 4 (Streamlit Corporate UI, SOTA Benchmarking & Thesis).

---

## Slide-by-Slide Speaker Notes

### Slide 1: Title Slide
> *"Good morning respected guide and committee members. Today I am presenting Progress Review 1 at the 25% completion milestone for my project: 'Adaptive Reinforcement Learning-Based RAG Optimization Framework for Corporate Knowledge Management'. So far, we have finalized the problem statement and research gap, designed the end-to-end adaptive RL architecture, constructed our multi-format enterprise corpus across five corporate departments, and implemented the unified document ingestion parser along with the RBAC role schema."*

### Slide 2: Problem Statement & Core Research Motivation
> *"Conventional RAG deployments apply uniform, static retrieval parameters—such as fixed top-k=5—across all queries. On simple factual lookups, this introduces irrelevant context dilution and unnecessary LLM token cost. On complex multi-clause queries, top-5 cuts off critical rules. Additionally, enterprise documents live across heterogeneous formats like DOCX, PDF, CSV, JSON, and Parquet, and standard pipelines lack pre-retrieval Role-Based Access Control. Our goal is to replace fixed retrieval heuristics with an adaptive Reinforcement Learning controller that optimizes accuracy, token cost, and latency while strictly enforcing corporate RBAC."*

### Slide 3: Proposed Adaptive Approach & Planned Architecture
> *"Our planned architecture has four tightly coupled stages. First, a Pre-Retrieval RBAC Security Layer filters unauthorized documents before similarity search. Second, a lightweight Query-Aware State Analyzer encodes query intent, length, and lexical signals into a compact state vector. Third, a LinUCB Contextual Bandit predicts the optimal retrieval configuration—adjusting Top-K, cutoff threshold, and dense/lexical/hybrid mode dynamically without expensive LLM fine-tuning. Fourth, a dual-stage hybrid retriever feeds grounded synthesis, and a multi-objective reward updates the bandit online."*

### Slide 4: Work Completed So Far (25% Milestone)
> *"For our first 25% milestone, four foundational deliverables are complete. First, we reviewed Standard RAG, Self-RAG, and Adaptive-RAG to establish our research gap around online bandit learning and pre-retrieval RBAC. Second, we built a multi-format corporate dataset covering HR, Finance, IT, Operations, and Legal with 14 master policies and 52 structured clauses exported across 7 formats. Third, we implemented the unified ingestion parser in `src/ingestion/parser.py` to normalize text, tables, and metadata. Fourth, we designed the 7-role RBAC permission matrix in `src/rbac/access_control.py` alongside a 50-query QA benchmark dataset."*

### Slide 5: Completed Enterprise Corpus & Ingestion Summary
> *"This summary table shows the exact corpus engineered in Stage 1: 14 clauses in HR, 12 in Finance, 11 in IT, 9 in Operations, and 6 in Legal, totaling 52 verified clauses across 42 DOCX/PDF/TXT documents plus consolidated CSV, Parquet, JSON, and JSONL datasets. Every document is mapped to its corresponding RBAC clearance tier—ranging from general internal access to strict Legal Counsel and Executive restrictions."*

### Slide 6: Remaining Work & Execution Plan (25% to 100%)
> *"Here is our execution roadmap for the remaining 75% of the project. In Stage 2 (25% to 50%), we will finish the section-preserving chunker, construct the Dense + BM25 Hybrid RRF baseline, and verify zero RBAC leakage. In Stage 3 (50% to 75%), we will implement the Query State Analyzer, integrate the LinUCB Contextual Bandit, and calibrate the multi-objective reward function. Finally, in Stage 4 (75% to 100%), we will deploy an interactive Streamlit multi-persona demo, benchmark against Self-RAG and Adaptive-RAG, and complete the final thesis documentation."*

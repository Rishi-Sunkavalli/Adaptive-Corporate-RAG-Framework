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

1. **Slide 1: Title Slide (25% Milestone)** — Project title, candidate metadata, repository link, and Review 1 agenda.
2. **Slide 2: Problem Statement & Core Research Motivation** — Fixed-K retrieval failure (context dilution vs starvation), departmental silos & RBAC gaps, and cost/latency overhead.
3. **Slide 3: Dataset Sourcing, Curation & Tabular CSV Format** — Exactly where the dataset is taken from (domain-standard enterprise SOP templates modeled on SHRM, ISO-27001/NIST, GAAP, BCP/DRP, GDPR) and how all datasets are formatted strictly in **CSV** (no JSON dataset files).
4. **Slide 4: Proposed RL Algorithm (Disjoint LinUCB Contextual Bandit)** — Detailed specification of the Contextual Multi-Armed Bandit algorithm (`LinUCB`), 6-D query state vector, 36 discrete retrieval parameter arms, multi-objective reward formula, and closed-form ridge regression updates.
5. **Slide 5: Work Completed (25%) & CSV Corpus Breakdown** — High-contrast summary table showing all 5 department CSV datasets (`52` clauses across `14` master policies + `50` CSV test queries) alongside completed literature survey, CSV ingestion parser (`src/ingestion/parser.py`), and 7-role RBAC schema (`src/rbac/access_control.py`).
6. **Slide 6: Remaining Work & Execution Plan (25% to 100%)** — Concrete 3-stage plan for Stage 2 (Chunking & Hybrid Baseline), Stage 3 (LinUCB Bandit Training), and Stage 4 (Streamlit Portal, SOTA Evaluation & Thesis).

---

## Slide-by-Slide Speaker Notes

### Slide 1: Title Slide
> *"Good morning respected guide and committee members. Today I am presenting Progress Review 1 at the 25% completion milestone for my project: 'Adaptive Reinforcement Learning-Based RAG Optimization Framework for Corporate Knowledge Management'. Today I will explain the core problem statement, where our corporate dataset is sourced from and how it is engineered in CSV format, the exact Disjoint LinUCB Reinforcement Learning algorithm we use, what we have built at this 25% milestone, and our roadmap for the remaining 75%."*

### Slide 2: Problem Statement & Core Research Motivation
> *"Conventional enterprise RAG deployments apply uniform static retrieval parameters—such as fixed top-k=5—across every user query. Short factual queries suffer from context dilution and wasted prompt tokens, while multi-clause cross-department queries starve when vital policy sections are truncated. At the same time, standard pipelines index corporate silos without Role-Based Access Control, risking leakage of confidential Finance or Legal documents. Our objective is to replace static heuristics with an adaptive Reinforcement Learning controller that tunes retrieval parameters per query while strictly enforcing RBAC."*

### Slide 3: Dataset Sourcing, Curation & Tabular CSV Format
> *"A common question is where our dataset comes from. Standard public QA benchmarks like SQuAD or MS MARCO do not contain corporate RBAC clearance tiers, department boundaries, or exact financial SLA figures such as '$50,000 CapEx limits'. Therefore, we curated a domain-representative synthetic enterprise dataset modeled on real corporate SOP frameworks—HR handbooks, ISO-27001 IT manuals, GAAP financial audit policies, Operations BCP/DRP SLA plans, and Legal GDPR/MSA contracts. All structured knowledge and QA benchmarks are stored strictly in CSV format—not JSON—specifically in `data/datasets/enterprise_kb_dataset.csv` (52 rows), five departmental CSVs under `data/datasets/departments/`, and `data/datasets/qa_benchmark_dataset.csv` (50 queries) plus `data/test_queries.csv`."*

### Slide 4: Proposed RL Algorithm: Disjoint LinUCB Contextual Bandit
> *"For our adaptive optimization engine, we use a **Contextual Multi-Armed Bandit** algorithm—specifically **Disjoint LinUCB (Linear Upper Confidence Bound)**—implemented in `src/rl_controller/bandit_agent.py`. Because choosing retrieval parameters for an incoming query is a single-step contextual decision rather than a multi-step game trajectory, LinUCB is ideal: it learns online in under 1 millisecond via closed-form ridge regression without needing GPU replay buffers or expensive LLM fine-tuning. Our `QueryStateAnalyzer` extracts a 6-dimensional context vector (bias, intent score, complexity, length bin, normalized word count, department signal). The bandit selects from 36 discrete arms (Top-K in {3,5,8} × Threshold in {0.35,0.50,0.65} × Mode in {Dense, Hybrid} × Rerank in {False,True}) using UCB scoring, and updates its weights from a multi-objective reward balancing retrieval relevance, faithfulness, and answer relevance against latency and token cost."*

### Slide 5: Work Completed (25%): CSV Dataset & Ingestion Foundation
> *"At the 25% milestone, we have completed the literature survey and gap analysis, compiled the entire 5-department enterprise knowledge base into structured CSV files (14 HR rows, 12 Finance rows, 11 IT rows, 9 Operations rows, and 6 Legal rows, totaling 52 clauses), built the unified CSV ingestion parser in `src/ingestion/parser.py`, and defined the 7-role RBAC permission schema in `src/rbac/access_control.py` along with the 50-query CSV benchmark."*

### Slide 6: Remaining Work & Execution Plan (25% to 100%)
> *"For the remaining 75% of the project: in Stage 2 (25% to 50%), we will finalize section-preserving chunking, build the Dense + BM25 Hybrid RRF retrieval baseline, and verify 0% RBAC leakage. In Stage 3 (50% to 75%), we will connect the 36-arm LinUCB bandit to the live retriever and tune the exploration alpha and reward weights for optimal token savings. Finally, in Stage 4 (75% to 100%), we will deliver the interactive multi-persona Streamlit corporate UI, run comparative benchmarks against Fixed and Heuristic baselines, and compile our final thesis."*

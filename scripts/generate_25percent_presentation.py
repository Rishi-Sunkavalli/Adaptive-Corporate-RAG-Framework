"""
Review 1 Progress Presentation Generator (25% Completion Milestone).
Generates a focused, high-contrast 6-slide 16:9 widescreen PowerPoint deck tailored
for presenting initial 25% project progress to the Project Guide / Review Committee:
  Slide 1: Title Slide (Review 1 • 25% Completion Milestone)
  Slide 2: Problem Statement & Industrial Challenges
  Slide 3: Dataset Source, Collection Approach & CSV Engineering (No JSON)
  Slide 4: Proposed RL Algorithm (Disjoint LinUCB Bandit) & System Approach
  Slide 5: Work Completed (~25%) & Departmental CSV Corpus Summary
  Slide 6: Remaining Work & Execution Roadmap (25% -> 100%)

Features explicit dark fills on all table cells and pure white / high-contrast accent
typography to guarantee complete legibility across all viewers.
"""

import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

# Slide Dimensions (16:9 Widescreen)
SLIDE_WIDTH = Inches(13.333)
SLIDE_HEIGHT = Inches(7.5)

# High-Contrast Palette
BG_COLOR = RGBColor(15, 23, 42)          # Deep Navy/Slate #0F172A
CARD_BG = RGBColor(30, 41, 59)           # Slate Card #1E293B
CARD_BORDER = RGBColor(51, 65, 85)       # Slate 700 #334155
ACCENT_BLUE = RGBColor(59, 130, 246)     # Brand Blue #3B82F6
ACCENT_CYAN = RGBColor(6, 182, 212)      # Cyan #06B6D4
ACCENT_GREEN = RGBColor(16, 185, 129)    # Emerald #10B981
ACCENT_AMBER = RGBColor(245, 158, 11)    # Amber #F59E0B
ACCENT_RED = RGBColor(248, 113, 113)     # Coral Red #F87171
ACCENT_PURPLE = RGBColor(168, 85, 247)   # Purple #A855F7

# High-Contrast Text Colors
TEXT_WHITE = RGBColor(255, 255, 255)     # Pure White
TEXT_LIGHT = RGBColor(241, 245, 249)     # Slate 100 #F1F5F9
TEXT_MUTED = RGBColor(203, 213, 225)     # Slate 300 #CBD5E1


def create_25percent_deck(output_pptx_path: str):
    prs = Presentation()
    prs.slide_width = SLIDE_WIDTH
    prs.slide_height = SLIDE_HEIGHT
    blank_layout = prs.slide_layouts[6]

    def add_base_slide(title: str, category: str = "PROGRESS REVIEW 1 • 25% MILESTONE"):
        slide = prs.slides.add_slide(blank_layout)

        # Slide Background
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_WIDTH, SLIDE_HEIGHT)
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_COLOR
        bg.line.color.rgb = BG_COLOR

        # Top Accent Header Bar
        top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(0.38), Inches(11.733), Inches(0.04))
        top_bar.fill.solid()
        top_bar.fill.fore_color.rgb = ACCENT_AMBER
        top_bar.line.color.rgb = ACCENT_AMBER

        # Category Tag
        cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.48), Inches(11.733), Inches(0.3))
        tf_cat = cat_box.text_frame
        tf_cat.word_wrap = True
        p_cat = tf_cat.paragraphs[0]
        p_cat.text = category.upper()
        p_cat.font.size = Pt(10)
        p_cat.font.bold = True
        p_cat.font.color.rgb = ACCENT_AMBER

        # Slide Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.78), Inches(11.733), Inches(0.75))
        tf_title = title_box.text_frame
        tf_title.word_wrap = True
        p_title = tf_title.paragraphs[0]
        p_title.text = title
        p_title.font.size = Pt(22)
        p_title.font.bold = True
        p_title.font.color.rgb = TEXT_WHITE

        # Footer Bar
        ft_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.733), Inches(0.3))
        tf_ft = ft_box.text_frame
        p_ft = tf_ft.paragraphs[0]
        p_ft.text = "Adaptive Corporate RAG Framework • Progress Review 1 (25% Completion) • Candidate: Rishi Sunkavalli"
        p_ft.font.size = Pt(8.5)
        p_ft.font.color.rgb = TEXT_MUTED

        return slide

    def add_card(slide, left, top, width, height, border_color=CARD_BORDER, bg_color=CARD_BG):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1.5)
        return card

    # =========================================================================
    # SLIDE 1: TITLE SLIDE (25% COMPLETION)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_WIDTH, SLIDE_HEIGHT)
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = BG_COLOR
    bg1.line.color.rgb = BG_COLOR

    bar1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.0), Inches(0.85), Inches(11.333), Inches(0.06))
    bar1.fill.solid()
    bar1.fill.fore_color.rgb = ACCENT_AMBER
    bar1.line.color.rgb = ACCENT_AMBER

    tag_box = s1.shapes.add_textbox(Inches(1.0), Inches(1.08), Inches(11.333), Inches(0.4))
    p_tag = tag_box.text_frame.paragraphs[0]
    p_tag.text = "PROJECT PROGRESS REVIEW 1 • 25% COMPLETION MILESTONE"
    p_tag.font.size = Pt(11)
    p_tag.font.bold = True
    p_tag.font.color.rgb = ACCENT_AMBER

    t_box = s1.shapes.add_textbox(Inches(1.0), Inches(1.5), Inches(11.333), Inches(1.7))
    tf_t = t_box.text_frame
    tf_t.word_wrap = True
    p_t = tf_t.paragraphs[0]
    p_t.text = "Adaptive Reinforcement Learning-Based RAG Optimization Framework"
    p_t.font.size = Pt(28)
    p_t.font.bold = True
    p_t.font.color.rgb = TEXT_WHITE

    p_sub = tf_t.add_paragraph()
    p_sub.text = "For Corporate Knowledge Management & Enterprise Document Intelligence"
    p_sub.font.size = Pt(16)
    p_sub.font.bold = True
    p_sub.font.color.rgb = ACCENT_CYAN
    p_sub.space_before = Pt(8)

    p_phase = tf_t.add_paragraph()
    p_phase.text = "Stage 1 (25% Done): Problem Formulation, CSV Dataset Sourcing, LinUCB RL Design & Unified Ingestion"
    p_phase.font.size = Pt(11.5)
    p_phase.font.italic = True
    p_phase.font.color.rgb = TEXT_LIGHT
    p_phase.space_before = Pt(6)

    # Candidate & Project Info Card
    add_card(s1, Inches(1.0), Inches(3.95), Inches(5.5), Inches(2.8), border_color=ACCENT_BLUE)
    info_tb = s1.shapes.add_textbox(Inches(1.2), Inches(4.12), Inches(5.1), Inches(2.5))
    tf_info = info_tb.text_frame
    tf_info.word_wrap = True

    info_lines = [
        ("Candidate Name:", "Rishi Sunkavalli"),
        ("Project Status:", "Stage 1 Completed (~25% Milestone)"),
        ("Department / Degree:", "Department of Computer Science & Engineering"),
        ("Institutional Guide:", "Faculty Project Supervisor / Guide"),
        ("Email Contact:", "sunkavallirshi@gmail.com"),
        ("Code Repository:", "github.com/Rishi-Sunkavalli/Adaptive-Corporate-RAG-Framework")
    ]
    for i, (label, val) in enumerate(info_lines):
        p = tf_info.paragraphs[0] if i == 0 else tf_info.add_paragraph()
        p.space_after = Pt(4)
        r_l = p.add_run()
        r_l.text = f"•  {label:<22} "
        r_l.font.size = Pt(9.5)
        r_l.font.bold = True
        r_l.font.color.rgb = TEXT_WHITE

        r_v = p.add_run()
        r_v.text = val
        r_v.font.size = Pt(9.5)
        r_v.font.color.rgb = ACCENT_CYAN if "github" in val or "25%" in val else TEXT_LIGHT

    # Review 1 Agenda Card
    add_card(s1, Inches(6.8), Inches(3.95), Inches(5.533), Inches(2.8), border_color=ACCENT_GREEN)
    sc_tb = s1.shapes.add_textbox(Inches(7.0), Inches(4.12), Inches(5.133), Inches(2.5))
    tf_sc = sc_tb.text_frame
    tf_sc.word_wrap = True

    p_sc_title = tf_sc.paragraphs[0]
    p_sc_title.text = "Review 1 Presentation Agenda (~25% Work)"
    p_sc_title.font.size = Pt(13)
    p_sc_title.font.bold = True
    p_sc_title.font.color.rgb = ACCENT_GREEN

    agenda_points = [
        ("1. Problem Statement", "Limitations of fixed-parameter RAG in enterprise silos."),
        ("2. Dataset Origin & CSV Format", "Where corporate policy data is sourced & CSV dataset structure."),
        ("3. Proposed RL Algorithm", "Why Disjoint LinUCB Contextual Bandit is used for RAG tuning."),
        ("4. Completed Work (25%)", "CSV corpus creation, unified parser & 7-role RBAC design."),
        ("5. Remaining Work (75%)", "Roadmap covering hybrid retrieval, bandit training & UI.")
    ]
    for item, desc in agenda_points:
        p = tf_sc.add_paragraph()
        p.space_after = Pt(4)
        r1 = p.add_run()
        r1.text = f"✔ {item}: "
        r1.font.bold = True
        r1.font.size = Pt(9)
        r1.font.color.rgb = TEXT_WHITE
        r2 = p.add_run()
        r2.text = desc
        r2.font.size = Pt(9)
        r2.font.color.rgb = TEXT_LIGHT

    # =========================================================================
    # SLIDE 2: PROBLEM STATEMENT & OBJECTIVES
    # =========================================================================
    s2 = add_base_slide("Problem Statement & Core Research Motivation", "Problem Formulation")

    card_w = Inches(3.7)
    card_h = Inches(5.0)
    top_pos = Inches(1.7)

    # Challenge 1
    add_card(s2, Inches(0.8), top_pos, card_w, card_h, border_color=RGBColor(239, 68, 68))
    tb_c1 = s2.shapes.add_textbox(Inches(1.0), top_pos + Inches(0.18), card_w - Inches(0.4), card_h - Inches(0.35))
    tf1 = tb_c1.text_frame
    tf1.word_wrap = True

    p = tf1.paragraphs[0]
    p.text = "1. Fixed-K Retrieval Failure"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = ACCENT_RED

    bullets1 = [
        ("Static Retrieval Parameters:", "Conventional RAG fixes top-k (e.g., k=5) and similarity cutoffs uniformly for every user query."),
        ("Context Dilution (Simple Queries):", "Direct factual lookups ('What is the annual leave?') retrieve redundant text that inflates token cost."),
        ("Context Starvation (Complex Queries):", "Multi-department comparative policies get truncated at k=5, omitting crucial compliance clauses."),
        ("Identified Gap:", "One static k cannot simultaneously satisfy brief lookups and complex multi-clause synthesis.")
    ]
    for b_title, b_desc in bullets1:
        p_b = tf1.add_paragraph()
        p_b.space_before = Pt(7)
        r1 = p_b.add_run()
        r1.text = f"• {b_title}\n  "
        r1.font.bold = True
        r1.font.size = Pt(9.5)
        r1.font.color.rgb = TEXT_WHITE
        r2 = p_b.add_run()
        r2.text = b_desc
        r2.font.size = Pt(9.2)
        r2.font.color.rgb = TEXT_LIGHT

    # Challenge 2
    add_card(s2, Inches(4.8), top_pos, card_w, card_h, border_color=ACCENT_AMBER)
    tb_c2 = s2.shapes.add_textbox(Inches(5.0), top_pos + Inches(0.18), card_w - Inches(0.4), card_h - Inches(0.35))
    tf2 = tb_c2.text_frame
    tf2.word_wrap = True

    p = tf2.paragraphs[0]
    p.text = "2. Corporate Silos & Security Risks"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = ACCENT_AMBER

    bullets2 = [
        ("Departmental Silos:", "Corporate guidelines live across separated HR, Finance, IT, Operations, and Legal repositories."),
        ("Numeric & Clause Fracturing:", "Naive token slicing splits tabular approval limits (e.g., '$50,000 CapEx limit') across chunks."),
        ("RBAC Access Vulnerabilities:", "Indexing all departments globally risks exposing confidential Legal MSAs or CapEx audits to junior staff."),
        ("Security Need:", "Role-Based Access Control (RBAC) must isolate documents BEFORE retrieval similarity scoring.")
    ]
    for b_title, b_desc in bullets2:
        p_b = tf2.add_paragraph()
        p_b.space_before = Pt(7)
        r1 = p_b.add_run()
        r1.text = f"• {b_title}\n  "
        r1.font.bold = True
        r1.font.size = Pt(9.5)
        r1.font.color.rgb = TEXT_WHITE
        r2 = p_b.add_run()
        r2.text = b_desc
        r2.font.size = Pt(9.2)
        r2.font.color.rgb = TEXT_LIGHT

    # Challenge 3
    add_card(s2, Inches(8.8), top_pos, card_w, card_h, border_color=ACCENT_CYAN)
    tb_c3 = s2.shapes.add_textbox(Inches(9.0), top_pos + Inches(0.18), card_w - Inches(0.4), card_h - Inches(0.35))
    tf3 = tb_c3.text_frame
    tf3.word_wrap = True

    p = tf3.paragraphs[0]
    p.text = "3. Cost Overhead & Research Goal"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    bullets3 = [
        ("High Token Waste:", "Over-retrieving context and always running heavy reranking wastes 40%+ LLM prompt tokens."),
        ("Lack of Online Adaptation:", "Static rule-based routers cannot adapt as query patterns and cost-latency SLAs shift."),
        ("Primary Objective:", "Design an online RL Contextual Bandit (LinUCB) that chooses retrieval parameters per query."),
        ("Target Outcomes:", "Maximize recall across exact codes + semantics while minimizing token usage and enforcing RBAC.")
    ]
    for b_title, b_desc in bullets3:
        p_b = tf3.add_paragraph()
        p_b.space_before = Pt(7)
        r1 = p_b.add_run()
        r1.text = f"• {b_title}\n  "
        r1.font.bold = True
        r1.font.size = Pt(9.5)
        r1.font.color.rgb = TEXT_WHITE
        r2 = p_b.add_run()
        r2.text = b_desc
        r2.font.size = Pt(9.2)
        r2.font.color.rgb = TEXT_LIGHT

    # =========================================================================
    # SLIDE 3: DATASET SOURCE, COLLECTION APPROACH & CSV FORMAT (NO JSON)
    # =========================================================================
    s3 = add_base_slide("Dataset Sourcing, Curation & Tabular CSV Format", "Dataset Provenance & Schema")

    # Left Card: Where the dataset is taken from
    add_card(s3, Inches(0.8), Inches(1.7), Inches(5.7), Inches(5.05), border_color=ACCENT_CYAN)
    tb_ds1 = s3.shapes.add_textbox(Inches(1.0), Inches(1.88), Inches(5.3), Inches(4.7))
    tf_ds1 = tb_ds1.text_frame
    tf_ds1.word_wrap = True

    p = tf_ds1.paragraphs[0]
    p.text = "Where Is the Dataset Taken From? (Source & Origin)"
    p.font.size = Pt(13.5)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    ds_origin_pts = [
        ("Why Not Public Benchmarks Alone?", "Public QA datasets (SQuAD, MS MARCO, TriviaQA) lack corporate RBAC clearance tiers, confidential department boundaries, and exact financial SLA figures."),
        ("Domain-Standard Corporate Templates:", "Policy documents are synthesized and modeled from real-world enterprise SOP standards (SHRM HR Handbooks, ISO-27001 / NIST IT Security SOPs, GAAP Finance Audit rules, BCP/DRP SLA manuals, & GDPR Legal standards)."),
        ("Multi-Format Source Documents:", "14 master corporate policies compiled as structured DOCX, PDF, and TXT manuals under data/documents/ (52 distinct policy sections/clauses)."),
        ("Ground-Truth QA Benchmark Design:", "50 corporate queries crafted across 4 difficulty/intent tiers (Factual, Procedural, Comparative, Security Probe) with verified expected_doc_id and expected_facts.")
    ]
    for title_pt, desc_pt in ds_origin_pts:
        p_pt = tf_ds1.add_paragraph()
        p_pt.space_before = Pt(7)
        r1 = p_pt.add_run()
        r1.text = f"• {title_pt}\n  "
        r1.font.bold = True
        r1.font.size = Pt(9.5)
        r1.font.color.rgb = TEXT_WHITE
        r2 = p_pt.add_run()
        r2.text = desc_pt
        r2.font.size = Pt(9.0)
        r2.font.color.rgb = TEXT_LIGHT

    # Right Card: Strictly CSV Format Architecture
    add_card(s3, Inches(6.8), Inches(1.7), Inches(5.733), Inches(5.05), border_color=ACCENT_GREEN)
    tb_ds2 = s3.shapes.add_textbox(Inches(7.0), Inches(1.88), Inches(5.333), Inches(4.7))
    tf_ds2 = tb_ds2.text_frame
    tf_ds2.word_wrap = True

    p = tf_ds2.paragraphs[0]
    p.text = "Structured CSV Dataset Format (Strictly CSV, No JSON)"
    p.font.size = Pt(13.5)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN

    ds_csv_pts = [
        ("1. Master Knowledge Base CSV:", "data/datasets/enterprise_kb_dataset.csv (52 rows x 14 columns). Flattens every policy clause into structured tabular columns: doc_id, department, title, security_clearance, allowed_roles, section_title, content, key_entities, word_count."),
        ("2. Departmental Policy CSVs:", "5 isolated CSV datasets under data/datasets/departments/: hr_policies_dataset.csv (14 rows), finance_policies_dataset.csv (12 rows), it_policies_dataset.csv (11 rows), operations_policies_dataset.csv (9 rows), legal_policies_dataset.csv (6 rows)."),
        ("3. QA Evaluation Benchmark CSV:", "data/datasets/qa_benchmark_dataset.csv & data/test_queries.csv (50 rows x 12 columns): id, query, department, intent, complexity, expected_doc_id, expected_section, expected_facts, min_role, optimal_k, optimal_mode."),
        ("4. Why CSV Format?", "Clean tabular readability in Pandas/Excel, deterministic schema validation, fast vectorized loading in src/ingestion/parser.py, and zero nested JSON overhead.")
    ]
    for title_pt, desc_pt in ds_csv_pts:
        p_pt = tf_ds2.add_paragraph()
        p_pt.space_before = Pt(7)
        r1 = p_pt.add_run()
        r1.text = f"• {title_pt}\n  "
        r1.font.bold = True
        r1.font.size = Pt(9.5)
        r1.font.color.rgb = TEXT_WHITE
        r2 = p_pt.add_run()
        r2.text = desc_pt
        r2.font.size = Pt(9.0)
        r2.font.color.rgb = TEXT_LIGHT

    # =========================================================================
    # SLIDE 4: PROPOSED RL ALGORITHM & ADAPTIVE APPROACH
    # =========================================================================
    s4 = add_base_slide("Proposed RL Algorithm: Disjoint LinUCB Contextual Bandit", "Reinforcement Learning Methodology")

    rl_cards = [
        ("1. RL Algorithm Type: Disjoint LinUCB Bandit",
         ACCENT_AMBER,
         [
             ("Algorithm Class:", "Contextual Multi-Armed Bandit — Disjoint Linear Upper Confidence Bound (LinUCB), implemented in src/rl_controller/bandit_agent.py."),
             ("Why LinUCB vs PPO / DQN?", "Query-by-query retrieval tuning is single-step (stateless between users). LinUCB requires zero GPU replay buffers or costly LLM weight fine-tuning."),
             ("Closed-Form Online Learning:", "Updates per-arm ridge regression matrices A_a (d x d) and reward vectors b_a (d x 1) in < 1 ms per query."),
             ("Exploration-Exploitation Balance:", "Selects arm a_t = argmax_a [ theta_a^T x_t + alpha * sqrt(x_t^T A_a^-1 x_t) ] using confidence parameter alpha.")
         ],
         Inches(0.8), Inches(1.7), Inches(5.7), Inches(2.55)),

        ("2. Context State Space (Query Feature Vector x_t)",
         ACCENT_CYAN,
         [
             ("State Analyzer (d = 6 Dimensions):", "src/rl_controller/state_analyzer.py maps every query to x_t in R^6 in < 1 ms:"),
             ("Feature [1] Bias Term:", "Constant 1.0 baseline intercept for linear arm weights."),
             ("Feature [2] Query Intent Score:", "Factual (0.2), Policy Verification (0.4), Procedural (0.7), Comparative (1.0)."),
             ("Feature [3-5] Complexity & Length:", "Numeric complexity (0.2/0.6/1.0), length bin score, & normalized word count."),
             ("Feature [6] Department Signal:", "Binary indicator (1.0 if department keyword detected, else 0.0).")
         ],
         Inches(6.8), Inches(1.7), Inches(5.733), Inches(2.55)),

        ("3. Discrete Action Space (36 Retrieval Configurations)",
         ACCENT_BLUE,
         [
             ("Combinatorial Parameter Space:", "src/rl_controller/action_space.py defines 3 x 3 x 2 x 2 = 36 candidate arms:"),
             ("Top-K Context Budget:", "k in {3, 5, 8} chunks (saves tokens on simple queries, expands recall on complex ones)."),
             ("Similarity Threshold (tau):", "tau in {0.35, 0.50, 0.65} to prune noisy low-relevance passages proactively."),
             ("Search Mode & Reranker:", "Mode in {Dense Vector, Dual-Stage Hybrid RRF} and Cross-Encoder Rerank in {False, True}.")
         ],
         Inches(0.8), Inches(4.4), Inches(5.7), Inches(2.45)),

        ("4. Multi-Objective Reward & RBAC Guardrail",
         ACCENT_GREEN,
         [
             ("Reward Formulation (R in [-1, +1]):", "src/rl_controller/reward_engine.py balances quality vs operational cost:"),
             ("Quality Gain Terms:", "+0.35 * RetrievalRelevance + 0.35 * Faithfulness + 0.15 * AnswerRelevance."),
             ("Cost Penalty Terms:", "-0.08 * NormalizedLatency (target 1200ms) - 0.07 * NormalizedTokens (target 2000)."),
             ("Hard Pre-Retrieval RBAC:", "7-role permission filter runs BEFORE vector/BM25 scoring, ensuring 0% security leaks.")
         ],
         Inches(6.8), Inches(4.4), Inches(5.733), Inches(2.45))
    ]

    for title, col, points, left, top, w, h in rl_cards:
        add_card(s4, left, top, w, h, border_color=col)
        tb = s4.shapes.add_textbox(left + Inches(0.2), top + Inches(0.12), w - Inches(0.4), h - Inches(0.24))
        tf = tb.text_frame
        tf.word_wrap = True

        p0 = tf.paragraphs[0]
        p0.text = title
        p0.font.size = Pt(12)
        p0.font.bold = True
        p0.font.color.rgb = col

        for p_label, p_text in points:
            p_pt = tf.add_paragraph()
            p_pt.space_before = Pt(3)
            r1 = p_pt.add_run()
            r1.text = f"• {p_label} "
            r1.font.bold = True
            r1.font.size = Pt(8.8)
            r1.font.color.rgb = TEXT_WHITE
            r2 = p_pt.add_run()
            r2.text = p_text
            r2.font.size = Pt(8.8)
            r2.font.color.rgb = TEXT_LIGHT

    # =========================================================================
    # SLIDE 5: WORK COMPLETED (~25% MILESTONE) & CSV CORPUS SUMMARY TABLE
    # =========================================================================
    s5 = add_base_slide("Work Completed (25%): CSV Dataset & Ingestion Foundation", "Completed Stage 1 Deliverables")

    # Outer Container Card
    add_card(s5, Inches(0.8), Inches(1.68), Inches(11.733), Inches(3.45), border_color=ACCENT_BLUE)

    rows = 6
    cols = 5
    tbl_shape = s5.shapes.add_table(rows, cols, Inches(0.95), Inches(1.82), Inches(11.433), Inches(3.15))
    table = tbl_shape.table

    table.columns[0].width = Inches(1.4)
    table.columns[1].width = Inches(3.433)
    table.columns[2].width = Inches(1.2)
    table.columns[3].width = Inches(2.8)
    table.columns[4].width = Inches(2.6)

    headers = [
        "Department",
        "Master Corporate Policies (14 Docs)",
        "CSV Rows\n(52 Clauses)",
        "Departmental CSV Dataset File",
        "RBAC Access Tier"
    ]

    for c, h in enumerate(headers):
        cell = table.cell(0, c)
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(30, 58, 138)
        cell.margin_left = Inches(0.1)
        cell.margin_right = Inches(0.1)
        cell.margin_top = Inches(0.06)
        cell.margin_bottom = Inches(0.06)
        cell.text = h
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(10)
            p.font.bold = True
            p.font.color.rgb = TEXT_WHITE

    corpus_rows = [
        ("HR", "HR-DOC-001 to 003 (Leave, Conduct, Hybrid Work)", "14 rows", "hr_policies_dataset.csv", "Internal (All 7 Roles)"),
        ("Finance", "FIN-DOC-001 to 003 (Travel, Procurement, CapEx)", "12 rows", "finance_policies_dataset.csv", "Mixed (General + Finance/Exec)"),
        ("IT", "IT-DOC-001 to 003 (Incident SLA, Cyber, Cloud Keys)", "11 rows", "it_policies_dataset.csv", "Mixed (General + IT/Ops/Exec)"),
        ("Operations", "OPS-DOC-001 to 003 (BCP/DRP, Support SLA, Supply)", "9 rows", "operations_policies_dataset.csv", "Restricted (Ops, IT, Finance, Exec)"),
        ("Legal", "LEGAL-DOC-001 to 002 (MSA Contracts, GDPR/CCPA)", "6 rows", "legal_policies_dataset.csv", "Strict (Legal Counsel & Exec)")
    ]

    for r, row in enumerate(corpus_rows, start=1):
        bg_row = RGBColor(24, 32, 47) if r % 2 == 1 else RGBColor(30, 41, 59)
        for c, val in enumerate(row):
            cell = table.cell(r, c)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg_row
            cell.margin_left = Inches(0.1)
            cell.margin_right = Inches(0.1)
            cell.margin_top = Inches(0.06)
            cell.margin_bottom = Inches(0.06)
            cell.text = val
            for p in cell.text_frame.paragraphs:
                if c == 0:
                    p.font.size = Pt(9.5)
                    p.font.bold = True
                    p.font.color.rgb = ACCENT_CYAN
                elif c == 2:
                    p.font.size = Pt(9.5)
                    p.font.bold = True
                    p.font.color.rgb = ACCENT_GREEN
                elif c == 4:
                    p.font.size = Pt(9.2)
                    p.font.color.rgb = TEXT_MUTED
                else:
                    p.font.size = Pt(9.2)
                    p.font.color.rgb = TEXT_LIGHT

    # Bottom Summary Card for 25% work
    add_card(s5, Inches(0.8), Inches(5.32), Inches(11.733), Inches(1.55), border_color=ACCENT_GREEN)
    tb_t = s5.shapes.add_textbox(Inches(1.0), Inches(5.4), Inches(11.333), Inches(1.4))
    tf_t = tb_t.text_frame
    tf_t.word_wrap = True

    p0 = tf_t.paragraphs[0]
    p0.text = "Summary of Completed Stage 1 Work (25% Milestone):"
    p0.font.size = Pt(11.5)
    p0.font.bold = True
    p0.font.color.rgb = ACCENT_GREEN

    p1 = tf_t.add_paragraph()
    p1.space_before = Pt(3)
    p1.text = (
        "1. Literature Gap & Architecture Design: Completed comparison of Standard RAG, Self-RAG, and Adaptive-RAG; formulated LinUCB bandit RL design.\n"
        "2. Strictly CSV Enterprise Datasets Built: Compiled enterprise_kb_dataset.csv (52 clauses), 5 department CSVs, and qa_benchmark_dataset.csv (50 QA pairs).\n"
        "3. Unified CSV Parser & RBAC Schema Ready: Implemented src/ingestion/parser.py for CSV ingestion and mapped 7-role RBAC rules in src/rbac/access_control.py."
    )
    p1.font.size = Pt(9.1)
    p1.font.color.rgb = TEXT_LIGHT

    # =========================================================================
    # SLIDE 6: REMAINING WORK & EXECUTION ROADMAP (25% -> 100%)
    # =========================================================================
    s6 = add_base_slide("Remaining Work & Execution Plan (25% to 100%)", "Remaining 75% Roadmap")

    col_w = Inches(3.7)
    col_h = Inches(5.0)
    top_p = Inches(1.7)

    phases = [
        ("Stage 2 (25% → 50%)",
         "Chunking & Hybrid Retrieval Baseline",
         ACCENT_BLUE,
         [
             ("Section-Preserving Chunker:", "Finalize clause-boundary chunking in src/ingestion/chunker.py to protect financial limits and SLA numbers."),
             ("Dense + BM25 Hybrid Index:", "Index CSV clauses into 384-d semantic vectors (all-MiniLM-L6-v2) alongside BM25 Okapi lexical search."),
             ("Pre-Retrieval RBAC Testing:", "Enforce 7-role permission masking before index retrieval and verify 0% unauthorized leakage."),
             ("Baseline Evaluation:", "Benchmark Dense vs BM25 vs Hybrid RRF recall on the 50 CSV test queries.")
         ],
         Inches(0.8)),

        ("Stage 3 (50% → 75%)",
         "LinUCB Policy Training & Tuning",
         ACCENT_AMBER,
         [
             ("Online Bandit Integration:", "Connect LinUCBAgent (36 arms, alpha exploration) to live QueryStateAnalyzer context vectors."),
             ("Policy Convergence Runs:", "Train bandit iteratively over multi-epoch query simulations to verify regret minimization."),
             ("Reward Calibration:", "Fine-tune weights between retrieval accuracy, faithfulness, latency, and token savings."),
             ("Dynamic Adaptation Check:", "Confirm bandit chooses k=3 for simple queries and k=8 Hybrid+Rerank for complex comparisons.")
         ],
         Inches(4.8)),

        ("Stage 4 (75% → 100%)",
         "Streamlit UI, SOTA Eval & Thesis",
         ACCENT_GREEN,
         [
             ("Interactive Corporate Portal:", "Deploy Streamlit dashboard supporting live persona switching across all 7 RBAC employee roles."),
             ("Side-by-Side RL Comparison:", "Display live comparison of Fixed Top-5 RAG vs Heuristic vs Adaptive LinUCB RL-RAG."),
             ("Final Benchmark Report:", "Compile Recall@5, MRR, Faithfulness, Token Savings, and Latency metrics across baselines."),
             ("Thesis & Release:", "Complete final academic thesis report, architecture plots, and clean GitHub release.")
         ],
         Inches(8.8))
    ]

    for stage, subtitle, col, items, left in phases:
        add_card(s6, left, top_p, col_w, col_h, border_color=col)
        tb = s6.shapes.add_textbox(left + Inches(0.2), top_p + Inches(0.18), col_w - Inches(0.4), col_h - Inches(0.35))
        tf = tb.text_frame
        tf.word_wrap = True

        p0 = tf.paragraphs[0]
        p0.text = stage
        p0.font.size = Pt(14)
        p0.font.bold = True
        p0.font.color.rgb = col

        p_sub = tf.add_paragraph()
        p_sub.text = subtitle
        p_sub.font.size = Pt(11)
        p_sub.font.bold = True
        p_sub.font.color.rgb = TEXT_WHITE
        p_sub.space_after = Pt(6)

        for label, desc in items:
            p_b = tf.add_paragraph()
            p_b.space_before = Pt(6)
            r1 = p_b.add_run()
            r1.text = f"• {label}\n  "
            r1.font.bold = True
            r1.font.size = Pt(9.2)
            r1.font.color.rgb = TEXT_WHITE
            r2 = p_b.add_run()
            r2.text = desc
            r2.font.size = Pt(8.9)
            r2.font.color.rgb = TEXT_LIGHT

    prs.save(output_pptx_path)
    print(f"Successfully generated 25% progress presentation at: {output_pptx_path}")


if __name__ == "__main__":
    out_path = sys.argv[1] if len(sys.argv) > 1 else "presentation/Adaptive_Corporate_RAG_25Percent_Review_Presentation.pptx"
    create_25percent_deck(out_path)

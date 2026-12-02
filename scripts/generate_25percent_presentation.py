"""
Review 1 Progress Presentation Generator (25% Completion Milestone).
Generates a focused, high-contrast 6-slide 16:9 widescreen PowerPoint deck tailored
for presenting initial 25% project progress to the Project Guide / Review Committee:
  Slide 1: Title Slide (Review 1 • 25% Completion Milestone)
  Slide 2: Problem Statement & Industrial Challenges
  Slide 3: Proposed Adaptive Approach & System Architecture
  Slide 4: Work Completed So Far (~25% Milestone)
  Slide 5: Completed Multi-Format Enterprise Corpus Summary
  Slide 6: Remaining Work & Execution Plan (25% -> 100%)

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
        p_ft.text = "Adaptive Corporate RAG Framework • Project Progress Review 1 (25% Completion) • Candidate: Rishi Sunkavalli"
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
    p_phase.text = "Stage 1 (25% Done): Problem Formulation, System Design, Multi-Format Datasets & Unified Ingestion"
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
    p_sc_title.text = "Review 1 Presentation Scope (~25% Work)"
    p_sc_title.font.size = Pt(13)
    p_sc_title.font.bold = True
    p_sc_title.font.color.rgb = ACCENT_GREEN

    agenda_points = [
        ("1. Problem Statement", "Limitations of fixed-parameter RAG across corporate silos."),
        ("2. Proposed Approach", "Adaptive LinUCB Bandit + Pre-Retrieval RBAC + Hybrid RRF."),
        ("3. Work Completed (25%)", "Literature gap, 5-dept dataset creation, & unified ingestion."),
        ("4. Corpus Breakdown", "Verified 52-clause multi-format dataset & 50-query QA schema."),
        ("5. Remaining Work (75%)", "Roadmap covering retrieval baseline, RL training, & UI.")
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
        ("Context Dilution (Simple Queries):", "Direct factual lookups ('What is the notice period?') retrieve redundant text that inflates token cost."),
        ("Context Starvation (Complex Queries):", "Multi-department comparative policies get truncated at k=5, omitting crucial compliance clauses."),
        ("Identified Gap:", "One static k cannot simultaneously satisfy brief lookups and complex multi-clause queries.")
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
        ("Format Heterogeneity:", "Corporate documents span fragmented formats: DOCX handbooks, PDF manuals, CSV logs, JSON, and Parquet."),
        ("Semantic Boundary Breaks:", "Naive fixed-token slicing splits tabular approval thresholds (e.g., '$50,000 limit') across chunks."),
        ("RBAC Access Vulnerabilities:", "Indexing all departments globally risks exposing restricted Finance or Legal contracts to unauthorized staff."),
        ("Security Need:", "Role-Based Access Control (RBAC) must isolate documents before retrieval similarity scoring.")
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
    p.text = "3. Latency Cost & Research Goal"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    bullets3 = [
        ("High Token Waste:", "Over-retrieving context and always running heavy reranking wastes 40%+ LLM prompt tokens."),
        ("Lack of Online Adaptation:", "Static rule-based routers cannot adapt as query patterns and cost targets evolve."),
        ("Primary Objective:", "Design an adaptive RL framework that predicts optimal retrieval parameters per query while enforcing RBAC."),
        ("Target Outcomes:", "Maximize recall across exact codes + semantics while cutting unnecessary token latency.")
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
    # SLIDE 3: PROPOSED ADAPTIVE APPROACH & SYSTEM ARCHITECTURE
    # =========================================================================
    s3 = add_base_slide("Proposed Adaptive Approach & Planned Architecture", "Proposed Methodology")

    arch_modules = [
        ("1. Pre-Retrieval RBAC Security Layer",
         ACCENT_BLUE,
         [
             ("Persona Verification:", "Every query carries user role & department context (7 corporate personas)."),
             ("Index-Time Permission Mask:", "Filters candidate document pool by document access matrix BEFORE search."),
             ("Zero Unauthorized Leakage:", "Prevents confidential Finance, IT security, or Legal contracts from entering LLM prompts."),
             ("Provenance Metadata:", "Attaches immutable source fields [Doc ID, Department, Section, Date].")
         ],
         Inches(0.8), Inches(1.7), Inches(5.7), Inches(2.5)),

        ("2. Query-Aware State Analyzer",
         ACCENT_CYAN,
         [
             ("Feature Extraction:", "Encodes incoming query into a compact state feature vector s in R^d."),
             ("Intent Profiling:", "Distinguishes simple factual lookups vs multi-clause comparative or procedural queries."),
             ("Lexical Signals:", "Measures token count, exact numeric/alphanumeric codes (e.g. 'P1 SLA'), and scope."),
             ("Low Latency Design:", "Lightweight feature extraction avoiding extra LLM calls prior to retrieval.")
         ],
         Inches(6.8), Inches(1.7), Inches(5.7), Inches(2.5)),

        ("3. RL Controller (LinUCB Contextual Bandit)",
         ACCENT_AMBER,
         [
             ("Zero LLM Fine-Tuning:", "Learns parameter selection online without costly backbone weight updates."),
             ("Dynamic Action Selection:", "Selects optimal tuple (Top-K, Similarity Threshold, Retrieval Mode, Reranker) per query:"),
             ("Top-K Control:", "Allocates k=3 for factual lookups vs k=8 for deep multi-policy queries."),
             ("Mode Selection:", "Routes between Dense Vector, BM25 Lexical, or Dual-Stage Hybrid RRF.")
         ],
         Inches(0.8), Inches(4.35), Inches(5.7), Inches(2.6)),

        ("4. Hybrid Retriever & Multi-Objective Reward",
         ACCENT_GREEN,
         [
             ("Dual-Stage Retrieval:", "Planned combination of dense embeddings + BM25 Okapi via Reciprocal Rank Fusion."),
             ("Grounded Citation Output:", "Generates concise responses strictly grounded with exact policy citations."),
             ("Multi-Objective Reward:", "Balances Answer Relevance & Groundedness against Token Cost & Latency penalties."),
             ("Closed-Loop Learning:", "Updates LinUCB ridge regression matrices online after each query episode.")
         ],
         Inches(6.8), Inches(4.35), Inches(5.7), Inches(2.6))
    ]

    for title, col, points, left, top, w, h in arch_modules:
        add_card(s3, left, top, w, h, border_color=col)
        tb = s3.shapes.add_textbox(left + Inches(0.2), top + Inches(0.12), w - Inches(0.4), h - Inches(0.24))
        tf = tb.text_frame
        tf.word_wrap = True

        p_t = tf.paragraphs[0]
        p_t.text = title
        p_t.font.size = Pt(12.5)
        p_t.font.bold = True
        p_t.font.color.rgb = col

        for p_label, p_text in points:
            p_l = tf.add_paragraph()
            p_l.space_before = Pt(3)
            r1 = p_l.add_run()
            r1.text = f"• {p_label} "
            r1.font.bold = True
            r1.font.size = Pt(8.8)
            r1.font.color.rgb = TEXT_WHITE
            r2 = p_l.add_run()
            r2.text = p_text
            r2.font.size = Pt(8.8)
            r2.font.color.rgb = TEXT_LIGHT

    # =========================================================================
    # SLIDE 4: WORK COMPLETED SO FAR (~25% MILESTONE)
    # =========================================================================
    s4 = add_base_slide("Work Completed So Far (25% Milestone Deliverables)", "Completed Stage 1 Work")

    done_25 = [
        ("1. Literature Survey & Research Gap Analysis",
         ACCENT_CYAN,
         [
             ("Reviewed Core Paradigms:", "Analyzed Standard RAG (Lewis et al.), Self-RAG (Asai et al.), and Adaptive-RAG (Jeong et al.)."),
             ("Identified Key Gaps:", "Existing systems rely on static heuristics or costly LLM fine-tuning, lacking online RL adaptation."),
             ("Security Deficit:", "None of the reviewed adaptive RAG baselines enforce pre-retrieval corporate RBAC boundaries."),
             ("Architecture Finalized:", "Completed theoretical formulation of state features, bandit arms, and reward terms.")
         ],
         Inches(0.8), Inches(1.7), Inches(5.7), Inches(2.5)),

        ("2. Multi-Format Enterprise Corpus Construction",
         ACCENT_BLUE,
         [
             ("5 Corporate Departments:", "Authored realistic policy documents for HR, Finance, IT, Operations, and Legal."),
             ("14 Master Documents / 52 Clauses:", "Structured 52 granular clauses covering leave, expenses ($50K), P1 SLAs, BCP, and GDPR."),
             ("7 Enterprise Formats:", "Exported all policies into .docx, .pdf, .txt (42 files) plus .csv, .parquet, .json, .jsonl."),
             ("Automated Dataset Builder:", "Built reproducible corpus generator script in scripts/build_datasets.py.")
         ],
         Inches(6.8), Inches(1.7), Inches(5.7), Inches(2.5)),

        ("3. Unified Multi-Format Ingestion Parser",
         ACCENT_GREEN,
         [
             ("Unified Parser Module:", "Implemented multi-format ingestion pipeline in src/ingestion/parser.py."),
             ("Cross-Format Extraction:", "Parses text, tables, and JSON/Parquet schemas into unified internal clause records."),
             ("Metadata Normalization:", "Preserves Document ID, Department, Section Title, Clearance Level, and Effective Date."),
             ("Data Integrity Verified:", "Validated complete ingestion readability across all 52 clauses and 7 file types.")
         ],
         Inches(0.8), Inches(4.35), Inches(5.7), Inches(2.5)),

        ("4. RBAC Role Schema & QA Benchmark Formulation",
         ACCENT_AMBER,
         [
             ("RBAC Role Hierarchy:", "Defined 7 corporate personas (Employee, HR, IT, Finance, Ops, Legal, Exec) in src/rbac/access_control.py."),
             ("Document Access Matrix:", "Mapped explicit allowed_roles across all 14 corporate documents (e.g., restricted IT/Finance/Legal docs)."),
             ("50-Query Test Suite:", "Designed 50 corporate QA benchmark pairs in data/datasets/qa_benchmark_dataset.json & .csv."),
             ("Query Diversity:", "Covered factual, numerical, comparative, and unauthorized access probe test scenarios.")
         ],
         Inches(6.8), Inches(4.35), Inches(5.7), Inches(2.5))
    ]

    for title, col, points, left, top, w, h in done_25:
        add_card(s4, left, top, w, h, border_color=col)
        tb = s4.shapes.add_textbox(left + Inches(0.2), top + Inches(0.14), w - Inches(0.4), h - Inches(0.28))
        tf = tb.text_frame
        tf.word_wrap = True

        p0 = tf.paragraphs[0]
        p0.text = title
        p0.font.size = Pt(12.5)
        p0.font.bold = True
        p0.font.color.rgb = col

        for p_label, p_text in points:
            p_pt = tf.add_paragraph()
            p_pt.space_before = Pt(4)
            r1 = p_pt.add_run()
            r1.text = f"• {p_label} "
            r1.font.bold = True
            r1.font.size = Pt(9.0)
            r1.font.color.rgb = TEXT_WHITE
            r2 = p_pt.add_run()
            r2.text = p_text
            r2.font.size = Pt(9.0)
            r2.font.color.rgb = TEXT_LIGHT

    # =========================================================================
    # SLIDE 5: COMPLETED ENTERPRISE CORPUS & DATASET SUMMARY TABLE
    # =========================================================================
    s5 = add_base_slide("Completed Enterprise Corpus & Ingestion Summary", "25% Dataset Deliverable")

    # Outer Container Card
    add_card(s5, Inches(0.8), Inches(1.68), Inches(11.733), Inches(3.55), border_color=ACCENT_BLUE)

    # High-Contrast Table (Explicit Dark Fills)
    rows = 6
    cols = 5
    tbl_shape = s5.shapes.add_table(rows, cols, Inches(0.95), Inches(1.82), Inches(11.433), Inches(3.25))
    table = tbl_shape.table

    table.columns[0].width = Inches(1.5)
    table.columns[1].width = Inches(3.433)
    table.columns[2].width = Inches(1.3)
    table.columns[3].width = Inches(2.5)
    table.columns[4].width = Inches(2.7)

    headers = [
        "Department",
        "Master Corporate Policies (14 Docs)",
        "Clauses\n(52 Total)",
        "Ingested File Formats",
        "RBAC Access Tier"
    ]

    for c, h in enumerate(headers):
        cell = table.cell(0, c)
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(30, 58, 138) # Deep Royal Navy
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
        ("HR", "HR-DOC-001 to 003 (Leave, Code of Conduct, Hybrid Work)", "14 clauses", "DOCX, PDF, TXT + JSON/CSV/Parquet", "Internal (All 7 Corporate Roles)"),
        ("Finance", "FIN-DOC-001 to 003 (Expenses, Procurement, CapEx)", "12 clauses", "DOCX, PDF, TXT + JSON/CSV/Parquet", "Mixed (General + Finance/Exec Only)"),
        ("IT", "IT-DOC-001 to 003 (Incident SLA, Access Cyber, Cloud Keys)", "11 clauses", "DOCX, PDF, TXT + JSON/CSV/Parquet", "Mixed (General + IT/Ops/Exec Only)"),
        ("Operations", "OPS-DOC-001 to 003 (BCP/DRP, Escalation SLA, Supply QA)", "9 clauses", "DOCX, PDF, TXT + JSON/CSV/Parquet", "Restricted (Ops, IT, Finance, Exec)"),
        ("Legal", "LEGAL-DOC-001 to 002 (MSA Contracts, GDPR/CCPA Manual)", "6 clauses", "DOCX, PDF, TXT + JSON/CSV/Parquet", "Strict (Legal Counsel & Exec Only)")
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

    # Bottom Summary Card
    add_card(s5, Inches(0.8), Inches(5.4), Inches(11.733), Inches(1.45), border_color=ACCENT_GREEN)
    tb_t = s5.shapes.add_textbox(Inches(1.0), Inches(5.48), Inches(11.333), Inches(1.3))
    tf_t = tb_t.text_frame
    tf_t.word_wrap = True

    p0 = tf_t.paragraphs[0]
    p0.text = "Stage 1 (25% Milestone) Data & Ingestion Readiness Summary:"
    p0.font.size = Pt(11.5)
    p0.font.bold = True
    p0.font.color.rgb = ACCENT_GREEN

    p1 = tf_t.add_paragraph()
    p1.space_before = Pt(3)
    p1.text = (
        "• Repository Data Assets Ready: 42 raw departmental documents (14 policies x DOCX/PDF/TXT) + consolidated CSV, Parquet, JSON, and JSONL corpora.\n"
        "• Benchmark Foundation Complete: 50 labeled QA evaluation pairs across all 5 departments prepared for retrieval testing.\n"
        "• Verified Ingestion Output: src/ingestion/parser.py parses and normalizes all 52 policy clauses with RBAC tags for Stage 2 indexing."
    )
    p1.font.size = Pt(9.2)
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
         "Baseline Retrieval & RBAC Engine",
         ACCENT_BLUE,
         [
             ("Section-Preserving Chunker:", "Complete hierarchical chunking in src/ingestion/chunker.py to protect financial tables and SLA numbers."),
             ("Dense + BM25 Hybrid Index:", "Build 384-d semantic index (all-MiniLM-L6-v2) alongside BM25 Okapi lexical search."),
             ("Reciprocal Rank Fusion:", "Implement RRF candidate scoring and integrate pre-retrieval RBAC permission masks."),
             ("Baseline Benchmarking:", "Verify Dense vs BM25 vs Hybrid recall and confirm 0% security leakage on the 50 QA queries.")
         ],
         Inches(0.8)),

        ("Stage 3 (50% → 75%)",
         "RL Bandit & Reward Calibration",
         ACCENT_AMBER,
         [
             ("Query State Analyzer:", "Implement real-time intent classification, length binning, and lexical complexity scoring."),
             ("LinUCB Bandit Controller:", "Integrate Contextual Bandit policy in src/rl_controller/ to select dynamic Top-K, cutoff, and mode."),
             ("Multi-Objective Reward:", "Calibrate reward weights balancing answer relevancy vs token usage and latency penalties."),
             ("Policy Training Runs:", "Run online training simulations tracking cumulative regret and parameter convergence.")
         ],
         Inches(4.8)),

        ("Stage 4 (75% → 100%)",
         "Corporate UI, SOTA Eval & Thesis",
         ACCENT_GREEN,
         [
             ("Interactive Corporate UI:", "Build Streamlit web portal supporting live switching across all 7 employee RBAC personas."),
             ("Side-by-Side Comparison:", "Visualize Static Top-5 RAG vs Adaptive RL-RAG token savings and live policy citations."),
             ("Final SOTA Benchmarking:", "Compare final framework against Self-RAG and Adaptive-RAG on accuracy, latency, and cost."),
             ("Thesis & Release:", "Finalize academic report, experimental plots, and clean GitHub release.")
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

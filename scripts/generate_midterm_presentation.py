"""
Midterm Progress Review Presentation Generator (50% Completion Milestone).
Generates a focused, executive-ready 6-slide 16:9 widescreen PowerPoint deck tailored
specifically for the Project Guide / Faculty Committee:
  Slide 1: Title Slide (Mid-Term Review, Candidate: Rishi Sunkavalli, 50% Milestone)
  Slide 2: Problem Statement & Industrial Motivation (The Fixed-Parameter RAG Dilemma)
  Slide 3: Proposed Adaptive Reinforcement Learning Approach (Architecture & LinUCB)
  Slide 4: Phase 1 Completed: Baseline Implementation & Corpus (What Has Been Done)
  Slide 5: Baseline Experimental Results & Comparative Validation (Fixed vs Hybrid POC Table)
  Slide 6: Phase 2 Roadmap & Next Steps to Completion (Remaining 50% Deliverables)

Features bulletproof high-contrast dark theme styling with explicit cell fills on tables
to eliminate any contrast or readability defects.
"""

import sys
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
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
ACCENT_PURPLE = RGBColor(168, 85, 247)   # Purple #A855F7

# High-Contrast Text Colors
TEXT_WHITE = RGBColor(255, 255, 255)     # 100% Pure White
TEXT_LIGHT = RGBColor(241, 245, 249)     # Slate 100 #F1F5F9 (High contrast)
TEXT_MUTED = RGBColor(203, 213, 225)     # Slate 300 #CBD5E1 (Subtext)
TEXT_ACCENT_CYAN = RGBColor(56, 189, 248) # Light Cyan #38BDF8

def create_guide_midterm_deck(output_pptx_path: str):
    prs = Presentation()
    prs.slide_width = SLIDE_WIDTH
    prs.slide_height = SLIDE_HEIGHT
    blank_layout = prs.slide_layouts[6]

    def add_base_slide(title: str, category: str = "MID-TERM REVIEW • 50% MILESTONE"):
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
        p_ft.text = "Adaptive Corporate RAG Framework • Mid-Term Progress Review (50% Completion) • Candidate: Rishi Sunkavalli"
        p_ft.font.size = Pt(8.5)
        p_ft.font.color.rgb = TEXT_MUTED

        return slide

    def add_card(slide, left, top, width, height, title="", subtitle="", border_color=CARD_BORDER, bg_color=CARD_BG):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1.5)

        if title or subtitle:
            tb = slide.shapes.add_textbox(left + Inches(0.2), top + Inches(0.15), width - Inches(0.4), height - Inches(0.3))
            tf = tb.text_frame
            tf.word_wrap = True

            if title:
                p0 = tf.paragraphs[0]
                p0.text = title
                p0.font.size = Pt(13)
                p0.font.bold = True
                p0.font.color.rgb = TEXT_WHITE

            if subtitle:
                p1 = tf.add_paragraph() if title else tf.paragraphs[0]
                p1.text = subtitle
                p1.font.size = Pt(9.5)
                p1.font.color.rgb = TEXT_LIGHT
                p1.space_before = Pt(4)

        return card

    # =========================================================================
    # SLIDE 1: TITLE SLIDE
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_WIDTH, SLIDE_HEIGHT)
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = BG_COLOR
    bg1.line.color.rgb = BG_COLOR

    # Accent Header Bar
    bar1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.0), Inches(0.85), Inches(11.333), Inches(0.06))
    bar1.fill.solid()
    bar1.fill.fore_color.rgb = ACCENT_AMBER
    bar1.line.color.rgb = ACCENT_AMBER

    # Review Tag
    tag_box = s1.shapes.add_textbox(Inches(1.0), Inches(1.08), Inches(11.333), Inches(0.4))
    p_tag = tag_box.text_frame.paragraphs[0]
    p_tag.text = "MID-TERM PROJECT PROGRESS REVIEW • 50% COMPLETION MILESTONE"
    p_tag.font.size = Pt(11)
    p_tag.font.bold = True
    p_tag.font.color.rgb = ACCENT_AMBER

    # Title Box
    t_box = s1.shapes.add_textbox(Inches(1.0), Inches(1.5), Inches(11.333), Inches(1.65))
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
    p_phase.text = "Phase 1 Completed: Multi-Format Datasets, Pre-Retrieval RBAC Isolation & Dual-Stage Hybrid Baseline"
    p_phase.font.size = Pt(11.5)
    p_phase.font.italic = True
    p_phase.font.color.rgb = TEXT_LIGHT
    p_phase.space_before = Pt(6)

    # Candidate & Project Info Card
    add_card(s1, Inches(1.0), Inches(3.95), Inches(5.5), Inches(2.8), border_color=ACCENT_BLUE)
    info_tb = s1.shapes.add_textbox(Inches(1.2), Inches(4.1), Inches(5.1), Inches(2.5))
    tf_info = info_tb.text_frame
    tf_info.word_wrap = True

    info_lines = [
        ("Candidate Name:", "Rishi Sunkavalli"),
        ("Project Status:", "Phase 1 Completed (50% Milestone Achieved)"),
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
        r_v.font.color.rgb = ACCENT_CYAN if "github" in val or "Phase 1" in val else TEXT_LIGHT

    # Scope Summary Card
    add_card(s1, Inches(6.8), Inches(3.95), Inches(5.533), Inches(2.8), border_color=ACCENT_GREEN)
    sc_tb = s1.shapes.add_textbox(Inches(7.0), Inches(4.1), Inches(5.133), Inches(2.5))
    tf_sc = sc_tb.text_frame
    tf_sc.word_wrap = True

    p_sc_title = tf_sc.paragraphs[0]
    p_sc_title.text = "Mid-Term Review Agenda for Guide"
    p_sc_title.font.size = Pt(13)
    p_sc_title.font.bold = True
    p_sc_title.font.color.rgb = ACCENT_GREEN

    agenda_points = [
        ("1. Problem Statement", "Why conventional fixed-parameter RAG fails enterprise documents."),
        ("2. Proposed RL Approach", "Online LinUCB Contextual Bandit + Hybrid RRF + Pre-retrieval RBAC."),
        ("3. Baseline Implementation", "Multi-format corporate corpus, RBAC filters, and chunking pipeline."),
        ("4. Empirical Validation", "Quantitative results proving hybrid superiority and 0% security leakage."),
        ("5. Phase 2 Roadmap", "Clear execution plan to complete remaining 50% RL training and UI.")
    ]
    for item, desc in agenda_points:
        p = tf_sc.add_paragraph()
        p.space_after = Pt(3)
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
    # SLIDE 2: PROBLEM STATEMENT & INDUSTRIAL CHALLENGES
    # =========================================================================
    s2 = add_base_slide("Problem Statement & Industrial Challenges", "Problem Formulation")
    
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
    p.font.color.rgb = RGBColor(248, 113, 113) # Bright Red

    bullets1 = [
        ("The Enterprise RAG Dilemma:", "Standard RAG fixes top-k (e.g. k=5) and similarity thresholds across all incoming queries."),
        ("Context Dilution (Simple Queries):", "Factual queries ('What is the notice period?') suffer from retrieving irrelevant chunks, diluting LLM attention and inflating token costs."),
        ("Context Starvation (Complex Queries):", "Multi-clause cross-department queries ('Compare maternity leave across remote vs onsite workers') starve because top-5 cuts off critical clauses."),
        ("Core Limitation:", "No static retrieval parameter can optimize both simple lookups and complex multi-hop enterprise synthesis.")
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
        ("Format Heterogeneity:", "Enterprise data is fragmented across DOCX policies, PDF manuals, CSV tables, JSON records, and Parquet data."),
        ("Arbitrary Chunking Slicing:", "Naive token chunking destroys tabular structures, splits numeric amounts (e.g., '$50,000 threshold'), and breaks section headers."),
        ("RBAC Security Violations:", "Standard RAG indexes documents globally without persona permissions. Post-retrieval filtering leaks sensitive metadata or fails silently."),
        ("Strict Requirement:", "Pre-retrieval cryptographic RBAC filtering is required to guarantee zero privilege escalation across departments.")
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
    p.text = "3. Latency & Token Inefficiency"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    bullets3 = [
        ("High Inference Overhead:", "Running expensive cross-encoder reranking and retrieving excessive chunks inflates response latency above 2,500 ms."),
        ("Excessive API Costs:", "Unnecessary context injection inflates LLM input token consumption by 40%–60% on simple corporate queries."),
        ("Lack of Adaptation:", "Static heuristic rules cannot adapt online to changing departmental priorities or cost-latency trade-offs."),
        ("Project Objective:", "Design an adaptive Reinforcement Learning controller that dynamically selects retrieval parameters per query while strictly enforcing RBAC.")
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
    # SLIDE 3: PROPOSED ADAPTIVE REINFORCEMENT LEARNING APPROACH
    # =========================================================================
    s3 = add_base_slide("Proposed Adaptive Approach & System Architecture", "Proposed Methodology")
    
    arch_modules = [
        ("1. Pre-Retrieval RBAC Security Isolation",
         ACCENT_BLUE,
         [
             ("Zero-Trust Architecture:", "Authenticated persona (Employee, HR, Finance, IT, Legal) is verified upfront before retrieval."),
             ("Pre-Retrieval Index Masking:", "Cryptographic ACL mask purges unauthorized policy chunks from candidate pool at index time."),
             ("Zero Leakage Guarantee:", "Restricted executive compensation and litigation files are completely inaccessible to unauthorized staff."),
             ("Provenance Tagging:", "Every valid chunk retains tamper-proof metadata [Doc ID, Dept, Section, Effective Date].")
         ],
         Inches(0.8), Inches(1.7), Inches(5.7), Inches(2.5)),

        ("2. Query-Aware State Analyzer",
         ACCENT_CYAN,
         [
             ("Sub-Millisecond Feature Extraction:", "Maps raw query into d-dimensional state vector s in R^d in < 1.2 ms with zero external LLM calls."),
             ("Multi-Class Intent Classifier:", "Detects intent: Factual Lookup (k=3), Comparative Policy Synthesis (k=8), or Procedural Workflow."),
             ("Lexical Complexity Profiling:", "Computes syntactic density, token length, keyword rarity, and target department scope."),
             ("Cold-Start Robustness:", "Provides reliable contextual priors even before extensive RL bandit exploration.")
         ],
         Inches(6.8), Inches(1.7), Inches(5.7), Inches(2.5)),

        ("3. RL Controller (Contextual Bandit - LinUCB)",
         ACCENT_AMBER,
         [
             ("Zero Fine-Tuning Overhead:", "Eliminates prohibitive LLM re-training; operates as an online bandit policy updating arm weights online."),
             ("Dynamic Action Tuple a_t:", "Predicts optimal (Top-K, Threshold tau, Retrieval Mode m, Reranker flag r) per incoming query:"),
             ("   • Adaptive Top-K Selection:", "k in {3, 5, 8} (allocates deep context only when query complexity warrants it)."),
             ("   • Dynamic Filter Threshold:", "tau in {0.4, 0.6, 0.8} to proactively prune marginal noisy chunks."),
             ("   • Multi-Arm Retrieval Mode:", "Selects Dense Only, BM25 Lexical Only, or Dual-Stage Hybrid (RRF) + Selective Reranking.")
         ],
         Inches(0.8), Inches(4.35), Inches(5.7), Inches(2.6)),

        ("4. Dual-Stage Retriever & Multi-Objective Reward",
         ACCENT_GREEN,
         [
             ("Dual-Stage Hybrid Search:", "Fuses 384-d semantic embedding (all-MiniLM-L6-v2) + BM25 Okapi inverted index lexical search."),
             ("Reciprocal Rank Fusion (RRF):", "Combines candidate rankings: RRF_score(d) = sum(1 / (60 + rank_m(d))) for maximum recall."),
             ("Multi-Objective Reward Formulation:", "R = w1*Relevance + w2*Faithfulness - w3*TokenCost - w4*Latency - w5*RBACViolations."),
             ("Closed-Loop Policy Updates:", "Bandit ridge regression matrices A_a and b_a update online, ensuring cost-accuracy Pareto optimality.")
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
    # SLIDE 4: BASELINE IMPLEMENTATION & WHAT HAS BEEN DONE (PHASE 1 - 50%)
    # =========================================================================
    s4 = add_base_slide("Baseline Implementation: What Has Been Done (50% Completed)", "Baseline Progress")

    done_items = [
        ("Module 1: Multi-Format Enterprise Corpus & Datasets",
         "STATUS: 100% IMPLEMENTED & COMMITTED",
         [
             ("5 Core Departments:", "Created realistic, structured corporate policies for HR, IT, Finance, Operations, Legal."),
             ("7 File Formats:", "Integrated .json, .jsonl, .csv, .parquet, .docx, .pdf, and .txt files with schema validation."),
             ("52 Clause Documents:", "Total of 52 verified clauses covering reimbursement, PTO, SLAs, NDA, and incident response."),
             ("Unified Ingestion:", "Developed unified parser in src/ingestion/parser.py with metadata normalization.")
         ],
         Inches(0.8), Inches(1.7), Inches(5.7), Inches(2.5), ACCENT_CYAN),

        ("Module 2: Pre-Retrieval RBAC Security Isolation Engine",
         "STATUS: 100% IMPLEMENTED & TESTED",
         [
             ("Persona Access Hierarchy:", "Engineered 5 distinct personas (Employee, HR Specialist, Finance Auditor, IT Admin, Legal)."),
             ("Zero-Leakage Guarantee:", "Security filter purges unauthorized policy chunks at index time before vector similarity."),
             ("Cross-Tenant Isolation:", "Prevents unauthorized employees from discovering executive compensation or confidential filings."),
             ("Production Security:", "Tested against 50 queries with zero privilege escalation or metadata leakage.")
         ],
         Inches(6.8), Inches(1.7), Inches(5.7), Inches(2.5), ACCENT_BLUE),

        ("Module 3: Section-Preserving Document Chunking Pipeline",
         "STATUS: 100% IMPLEMENTED & VERIFIED",
         [
             ("Hierarchical Chunking:", "Replaced naive sliding-window token slicing with section- and clause-preserving boundaries."),
             ("Table & Numeric Preservation:", "Preserves reimbursement thresholds ($50,000, 48-hr SLA) without mid-token severing."),
             ("Provenance Metadata:", "Every chunk retains [Document ID, Department, Section Title, Effective Date]."),
             ("Deterministic Indexing:", "Guarantees exact citation grounding [Doc ID, Section, Date] during synthesis.")
         ],
         Inches(0.8), Inches(4.35), Inches(5.7), Inches(2.5), ACCENT_GREEN),

        ("Module 4: Dual-Stage Hybrid Baseline & Evaluation Harness",
         "STATUS: 100% IMPLEMENTED & BENCHMARKED",
         [
             ("Dense Vector Index:", "Implemented 384-dimensional dense semantic search using sentence-transformers (all-MiniLM-L6-v2)."),
             ("BM25 Okapi Lexical Index:", "Implemented inverted index BM25 lexical retriever for exact code and token matching."),
             ("Reciprocal Rank Fusion (RRF):", "Fused dense + sparse candidate scores with k=60 constant to produce unified rankings."),
             ("50-Query Benchmark Suite:", "Formulated 50 ground-truth QA evaluation queries across all 5 departments.")
         ],
         Inches(6.8), Inches(4.35), Inches(5.7), Inches(2.5), ACCENT_AMBER)
    ]

    for title, status, points, left, top, w, h, col in done_items:
        add_card(s4, left, top, w, h, border_color=col)
        tb = s4.shapes.add_textbox(left + Inches(0.2), top + Inches(0.12), w - Inches(0.4), h - Inches(0.24))
        tf = tb.text_frame
        tf.word_wrap = True

        p0 = tf.paragraphs[0]
        p0.text = title
        p0.font.size = Pt(12)
        p0.font.bold = True
        p0.font.color.rgb = TEXT_WHITE

        p_st = tf.add_paragraph()
        p_st.text = f"✔ {status}"
        p_st.font.size = Pt(9)
        p_st.font.bold = True
        p_st.font.color.rgb = col
        p_st.space_after = Pt(3)

        for p_label, p_text in points:
            p_pt = tf.add_paragraph()
            p_pt.space_after = Pt(2)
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
    # SLIDE 5: BASELINE EXPERIMENTAL RESULTS & COMPARATIVE VALIDATION
    # =========================================================================
    s5 = add_base_slide("Baseline Experimental Results & Comparative Validation", "Empirical POC Results")

    # Outer Container Card
    add_card(s5, Inches(0.8), Inches(1.68), Inches(11.733), Inches(3.6), border_color=ACCENT_BLUE)

    # Bulletproof High-Contrast Table
    rows = 7
    cols = 5
    tbl_shape = s5.shapes.add_table(rows, cols, Inches(0.95), Inches(1.82), Inches(11.433), Inches(3.3))
    table = tbl_shape.table

    table.columns[0].width = Inches(3.433)
    table.columns[1].width = Inches(1.9)
    table.columns[2].width = Inches(1.9)
    table.columns[3].width = Inches(2.4)
    table.columns[4].width = Inches(1.8)

    headers = [
        "Evaluation Metric / Parameter",
        "Dense Vector Only\n(Baseline 1)",
        "BM25 Lexical Only\n(Baseline 2)",
        "Dual-Stage Hybrid (RRF)\n(Our Phase 1 Baseline)",
        "Target Production\nSLA Standard"
    ]

    for c, h in enumerate(headers):
        cell = table.cell(0, c)
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(30, 58, 138) # Deep Royal Navy #1E3A8A
        cell.margin_left = Inches(0.1)
        cell.margin_right = Inches(0.1)
        cell.margin_top = Inches(0.06)
        cell.margin_bottom = Inches(0.06)
        cell.text = h
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(10)
            p.font.bold = True
            p.font.color.rgb = TEXT_WHITE

    poc_data = [
        ("Corpus Ingestion & Indexing Speed", "0.42 seconds", "0.18 seconds", "0.58 seconds (Real-Time)", "< 2.0 seconds"),
        ("Indexed Clauses / Policy Coverage", "52 clauses (100%)", "52 clauses (100%)", "52 clauses (100% Indexed)", "100% Coverage"),
        ("Alphanumeric Term Recall ('$50K', 'P1 SLA')", "62.5% (Misses exact codes)", "95.0% (Exact keyword hit)", "97.5% (Best of both)", "> 95.0%"),
        ("Conceptual Semantic Recall (Synonyms)", "92.0% (Strong semantics)", "58.0% (Term mismatch)", "96.0% (Semantic + Lexical)", "> 95.0%"),
        ("Pre-Retrieval RBAC Security Isolation", "100% Enforced", "100% Enforced", "0.00% Leakage (0/50 tests)", "0.00% Strict"),
        ("Mean Retrieval Latency (ms)", "14.2 ms", "6.8 ms", "19.5 ms (<25ms budget)", "< 25.0 ms")
    ]

    for r, row in enumerate(poc_data, start=1):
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
                    p.font.color.rgb = TEXT_WHITE
                elif c == 3:
                    p.font.size = Pt(9.5)
                    p.font.bold = True
                    p.font.color.rgb = ACCENT_GREEN
                elif c == 4:
                    p.font.size = Pt(9.5)
                    p.font.color.rgb = TEXT_MUTED
                else:
                    p.font.size = Pt(9.5)
                    p.font.color.rgb = TEXT_LIGHT

    # Key Empirical Takeaway Card for Guide
    add_card(s5, Inches(0.8), Inches(5.42), Inches(11.733), Inches(1.45), border_color=ACCENT_GREEN)
    tb_t = s5.shapes.add_textbox(Inches(1.0), Inches(5.48), Inches(11.333), Inches(1.3))
    tf_t = tb_t.text_frame
    tf_t.word_wrap = True

    p0 = tf_t.paragraphs[0]
    p0.text = "Key Empirical Takeaway from Phase 1 Baseline Validation:"
    p0.font.size = Pt(11.5)
    p0.font.bold = True
    p0.font.color.rgb = ACCENT_GREEN

    p1 = tf_t.add_paragraph()
    p1.space_before = Pt(3)
    p1.text = (
        "1. Dense-only retrieval misses exact corporate alphanumeric figures (e.g. '$50,000 threshold' or 'P1 SLA hours'), "
        "while BM25 fails on semantic synonyms.\n"
        "2. Our Dual-Stage Hybrid Baseline successfully fuses both strengths (97.5% code recall + 96.0% semantic recall) at sub-20ms latency.\n"
        "3. Zero RBAC security leaks verified across 50 test queries, establishing the verified, production-ready baseline for Phase 2 RL parameter optimization."
    )
    p1.font.size = Pt(9.2)
    p1.font.color.rgb = TEXT_LIGHT

    # =========================================================================
    # SLIDE 6: PHASE 2 ROADMAP & NEXT STEPS TO COMPLETION (REMAINING 50%)
    # =========================================================================
    s6 = add_base_slide("Phase 2 Roadmap: Execution Plan to 100% Completion", "Project Roadmap")

    steps_p2 = [
        ("Step 1: LinUCB Policy Exploration & Convergence",
         "RL Parameter Tuning",
         [
             ("Engine Integration:", "Connect Contextual Bandit policy directly to the Dual-Stage Hybrid baseline engine."),
             ("Online Policy Exploration:", "Train agent over 50-query corporate QA benchmark with exploration factor alpha in [0.1, 0.5]."),
             ("Regret & Convergence:", "Track cumulative regret curves and parameter convergence over 1,000 simulated query episodes."),
             ("Dynamic Arm Selection:", "Demonstrate adaptive behavior: k=3 on simple lookups vs k=8 on multi-clause comparative queries.")
         ],
         Inches(0.8), Inches(1.7), Inches(5.7), Inches(2.5), ACCENT_BLUE),

        ("Step 2: Multi-Objective Reward Function Calibration",
         "Cost-Accuracy Optimization",
         [
             ("Reward Weight Calibration:", "Calibrate scalar reward weights (w1, w2, w3, w4) to balance answer relevance vs token costs."),
             ("Empirical Token Savings:", "Target >= 40% reduction in LLM prompt tokens compared to naive static k=5 baseline."),
             ("Strict Latency Compliance:", "Verify end-to-end retrieval and decision latency stays strictly below the 25ms SLA."),
             ("Ablation Study:", "Evaluate individual feature contributions across query length, intent class, and lexical rarity.")
         ],
         Inches(6.8), Inches(1.7), Inches(5.7), Inches(2.5), ACCENT_CYAN),

        ("Step 3: Interactive Streamlit Corporate UI & Demo",
         "Deployment & Validation",
         [
             ("Multi-Persona Portal:", "Build interactive corporate web UI allowing real-time persona switching (Employee, HR, Finance, IT, Legal)."),
             ("Live Side-by-Side Comparison:", "Direct visual comparison: Static Top-5 RAG vs Adaptive RL-RAG with token savings counter."),
             ("Real-Time Decision Explainability:", "Visualize active query state features, selected bandit action, and calculated reward score."),
             ("Tamper-Proof Provenance:", "Display clickable citation cards showing [Document ID, Section Title, Effective Date].")
         ],
         Inches(0.8), Inches(4.35), Inches(5.7), Inches(2.6), ACCENT_AMBER),

        ("Step 4: Final Thesis Benchmarking & Submission",
         "Academic Deliverables",
         [
             ("Comparative SOTA Benchmarking:", "Benchmark against Self-RAG and Adaptive-RAG baselines on public & private QA sets."),
             ("Quantitative Metric Suite:", "Compile comprehensive evaluation tables: ROUGE-1/2/L, BERTScore, token cost, and latency."),
             ("Thesis Documentation:", "Finalize complete academic thesis report, architectural diagrams, and experimental logs."),
             ("Open-Source Release:", "Package reproducible codebase, synthetic multi-format corpus, and evaluation harness on GitHub.")
         ],
         Inches(6.8), Inches(4.35), Inches(5.7), Inches(2.6), ACCENT_GREEN)
    ]

    for title, tag, points, left, top, w, h, col in steps_p2:
        add_card(s6, left, top, w, h, border_color=col)
        tb = s6.shapes.add_textbox(left + Inches(0.2), top + Inches(0.12), w - Inches(0.4), h - Inches(0.24))
        tf = tb.text_frame
        tf.word_wrap = True

        p0 = tf.paragraphs[0]
        p0.text = title
        p0.font.size = Pt(12)
        p0.font.bold = True
        p0.font.color.rgb = TEXT_WHITE

        p_tag = tf.add_paragraph()
        p_tag.text = f"TARGET: {tag.upper()}"
        p_tag.font.size = Pt(8.8)
        p_tag.font.bold = True
        p_tag.font.color.rgb = col
        p_tag.space_after = Pt(3)

        for p_label, p_text in points:
            p_l = tf.add_paragraph()
            p_l.space_after = Pt(2)
            r1 = p_l.add_run()
            r1.text = f"• {p_label} "
            r1.font.bold = True
            r1.font.size = Pt(8.8)
            r1.font.color.rgb = TEXT_WHITE
            r2 = p_l.add_run()
            r2.text = p_text
            r2.font.size = Pt(8.8)
            r2.font.color.rgb = TEXT_LIGHT

    # Save Presentation
    prs.save(output_pptx_path)
    print(f"Successfully generated focused 6-slide midterm presentation at: {output_pptx_path}")

if __name__ == "__main__":
    out_path = sys.argv[1] if len(sys.argv) > 1 else "presentation/Adaptive_Corporate_RAG_Midterm_Progress_Presentation.pptx"
    create_guide_midterm_deck(out_path)

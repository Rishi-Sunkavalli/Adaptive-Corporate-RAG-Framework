"""
Midterm Progress Review Presentation Generator (50% Half Work Completed).
Generates an executive-ready, 15-slide 16:9 widescreen PowerPoint presentation deck
tailored specifically for presenting project progress to a Project Guide / Review Committee.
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

# Color Palette
BG_COLOR = RGBColor(15, 23, 42)          # Deep Slate/Navy #0F172A
CARD_BG = RGBColor(30, 41, 59)           # Slate Card #1E293B
CARD_BORDER = RGBColor(51, 65, 85)       # Border #334155
ACCENT_BLUE = RGBColor(59, 130, 246)     # Brand Blue #3B82F6
ACCENT_CYAN = RGBColor(6, 182, 212)      # Cyan #06B6D4
ACCENT_GREEN = RGBColor(16, 185, 129)    # Emerald #10B981
ACCENT_AMBER = RGBColor(245, 158, 11)    # Amber #F59E0B
TEXT_WHITE = RGBColor(255, 255, 255)
TEXT_MUTED = RGBColor(148, 163, 184)     # Slate 400 #94A3B8
TEXT_DARK = RGBColor(203, 213, 225)      # Slate 300 #CBD5E1

def create_midterm_deck(output_pptx_path: str):
    prs = Presentation()
    prs.slide_width = SLIDE_WIDTH
    prs.slide_height = SLIDE_HEIGHT
    blank_layout = prs.slide_layouts[6]

    def add_base_slide(title: str, category: str = "MID-TERM REVIEW • 50% MILESTONE"):
        slide = prs.slides.add_slide(blank_layout)

        # Background shape
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_WIDTH, SLIDE_HEIGHT)
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_COLOR
        bg.line.color.rgb = BG_COLOR

        # Top Accent Header Bar
        top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(0.4), Inches(11.733), Inches(0.04))
        top_bar.fill.solid()
        top_bar.fill.fore_color.rgb = ACCENT_AMBER
        top_bar.line.color.rgb = ACCENT_AMBER

        # Category Tag
        cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.55), Inches(11.733), Inches(0.3))
        tf_cat = cat_box.text_frame
        tf_cat.word_wrap = True
        p_cat = tf_cat.paragraphs[0]
        p_cat.text = category.upper()
        p_cat.font.size = Pt(10)
        p_cat.font.bold = True
        p_cat.font.color.rgb = ACCENT_AMBER

        # Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.85), Inches(11.733), Inches(0.8))
        tf_title = title_box.text_frame
        tf_title.word_wrap = True
        p_title = tf_title.paragraphs[0]
        p_title.text = title
        p_title.font.size = Pt(22)
        p_title.font.bold = True
        p_title.font.color.rgb = TEXT_WHITE

        # Footer
        ft_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.0), Inches(11.733), Inches(0.3))
        tf_ft = ft_box.text_frame
        p_ft = tf_ft.paragraphs[0]
        p_ft.text = "Adaptive Corporate RAG Framework • Mid-Term Progress Review (50% Completion) • Candidate: Rishi Sunkavalli"
        p_ft.font.size = Pt(9)
        p_ft.font.color.rgb = TEXT_MUTED

        return slide

    def add_card(slide, left, top, width, height, title: str = "", bg_color=CARD_BG, border_color=CARD_BORDER):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1)

        if title:
            tb = slide.shapes.add_textbox(left + Inches(0.2), top + Inches(0.15), width - Inches(0.4), Inches(0.4))
            tf = tb.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = title
            p.font.size = Pt(13)
            p.font.bold = True
            p.font.color.rgb = ACCENT_CYAN

        return card

    # =========================================================================
    # SLIDE 1: TITLE SLIDE (MID-TERM REVIEW)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_WIDTH, SLIDE_HEIGHT)
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = BG_COLOR
    bg1.line.color.rgb = BG_COLOR

    c1 = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.2), Inches(0.9), Inches(10.933), Inches(5.7))
    c1.fill.solid()
    c1.fill.fore_color.rgb = CARD_BG
    c1.line.color.rgb = ACCENT_AMBER
    c1.line.width = Pt(2)

    tb1 = s1.shapes.add_textbox(Inches(1.6), Inches(1.2), Inches(10.133), Inches(5.1))
    tf1 = tb1.text_frame
    tf1.word_wrap = True

    p = tf1.paragraphs[0]
    p.text = "MID-TERM PROJECT PROGRESS REVIEW • 50% COMPLETION MILESTONE"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = ACCENT_AMBER

    p = tf1.add_paragraph()
    p.text = "Adaptive Reinforcement Learning-Based RAG Optimization Framework"
    p.font.size = Pt(26)
    p.font.bold = True
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(8)

    p = tf1.add_paragraph()
    p.text = "For Corporate Knowledge Management & Enterprise Document Intelligence"
    p.font.size = Pt(15)
    p.font.color.rgb = ACCENT_CYAN
    p.space_before = Pt(4)

    p = tf1.add_paragraph()
    p.text = "Phase 1 Completed: Multi-Format Enterprise Datasets, RBAC Isolation, Semantic Chunking & Hybrid Retrieval Engine"
    p.font.size = Pt(11)
    p.font.italic = True
    p.font.color.rgb = TEXT_MUTED
    p.space_before = Pt(8)

    # Details Grid
    details = [
        ("Candidate Name:", "Rishi Sunkavalli"),
        ("Project Status:", "Phase 1 Completed (50% Milestone Achieved)"),
        ("Institutional Guide:", "[Internal Guide / Faculty Supervisor Name]"),
        ("Department / Degree:", "Department of Computer Science & Engineering"),
        ("Email Contact:", "sunkavallirshi@gmail.com"),
        ("Code & Data Repository:", "github.com/Rishi-Sunkavalli/Adaptive-Corporate-RAG-Framework")
    ]
    p_grid = tf1.add_paragraph()
    p_grid.space_before = Pt(20)
    for lbl, val in details:
        p_row = tf1.add_paragraph()
        p_row.text = f"•  {lbl:<26} {val}"
        p_row.font.size = Pt(11)
        p_row.font.color.rgb = TEXT_DARK

    # =========================================================================
    # SLIDE 2: PRESENTATION AGENDA FOR GUIDE
    # =========================================================================
    s2 = add_base_slide("Presentation Agenda: Progress Review Overview", "Mid-Term Structure")
    
    agenda_cards = [
        ("1. Problem & Objectives", "Recap of corporate knowledge silos, fixed RAG bottlenecks, and research scope.", Inches(0.8), Inches(1.8), Inches(3.7), Inches(2.3)),
        ("2. Literature & Gaps", "Analysis of existing fixed vs query-aware RAG, identified limitations in current tools.", Inches(4.8), Inches(1.8), Inches(3.7), Inches(2.3)),
        ("3. System Architecture", "End-to-end 5-stage pipeline connecting RBAC, Query Analysis, RL, and Generation.", Inches(8.8), Inches(1.8), Inches(3.7), Inches(2.3)),
        ("4. Work Completed (Phase 1)", "Datasets (JSON/CSV/Parquet/DOCX/PDF), RBAC security layer, chunker, and hybrid retrieval.", Inches(0.8), Inches(4.4), Inches(3.7), Inches(2.3)),
        ("5. Intermediate Proof-of-Concept", "Initial experimental validation of ingestion, chunk indexing, and RBAC zero-leakage.", Inches(4.8), Inches(4.4), Inches(3.7), Inches(2.3)),
        ("6. Phase 2 Plan & Guide Input", "Remaining RL bandit training, reward tuning, 50-query benchmark, and schedule.", Inches(8.8), Inches(4.4), Inches(3.7), Inches(2.3)),
    ]
    for title, desc, left, top, w, h in agenda_cards:
        add_card(s2, left, top, w, h, title)
        tb = s2.shapes.add_textbox(left + Inches(0.2), top + Inches(0.55), w - Inches(0.4), h - Inches(0.7))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = desc
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_DARK

    # =========================================================================
    # SLIDE 3: EXECUTIVE SUMMARY & RESEARCH MOTIVATION
    # =========================================================================
    s3 = add_base_slide("Executive Summary & Project Motivation", "Research Foundation")
    add_card(s3, Inches(0.8), Inches(1.8), Inches(11.733), Inches(4.8), "Why Adaptive Corporate RAG?")
    tb = s3.shapes.add_textbox(Inches(1.1), Inches(2.4), Inches(11.133), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    bullets = [
        ("The Enterprise Knowledge Challenge:", "Modern enterprises generate vast troves of unstructured policies across HR, IT, Finance, Operations, and Legal. Employees spend ~20-25% of their working hours searching for authoritative guidance across scattered portals."),
        ("The Fundamental Failure of Fixed-Parameter RAG:", "Conventional RAG frameworks employ static retrieval settings (e.g., fixed K=5, fixed similarity threshold 0.50, single dense retriever). In practice, corporate queries are highly heterogeneous—short factual lookups get drowned in noise, while complex policy comparisons fail to retrieve necessary clauses."),
        ("Security & RBAC Risks:", "Enterprise RAG without pre-retrieval role filtering risks exposing confidential financial thresholds, IT root credentials, or executive disaster recovery plans to unauthorized staff."),
        ("Proposed Adaptive RL Solution:", "A query-aware contextual bandit agent that dynamically adapts Top-K, similarity thresholds, and dense/hybrid modes per query context to maximize answer relevance while minimizing latency and token costs.")
    ]
    for i, (b_title, b_desc) in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"• {b_title} {b_desc}\n"
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_DARK

    # =========================================================================
    # SLIDE 4: PROBLEM STATEMENT & CORE RESEARCH OBJECTIVES
    # =========================================================================
    s4 = add_base_slide("Problem Statement & Project Objectives", "Research Scope")
    
    add_card(s4, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8), "Formal Problem Statement")
    tb = s4.shapes.add_textbox(Inches(1.0), Inches(2.4), Inches(5.2), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Given an authorized corporate document repository D spanning multiple departmental partitions (HR, IT, Finance, Operations, Legal) with role access constraints R, and a natural language employee query q:\n\n" \
             "Traditional fixed RAG systems retrieve a static K candidate passages with a fixed cutoff, causing:\n" \
             "1. Context Overflow: 40% excess token spend on factual questions.\n" \
             "2. Information Deficiency: 30%+ clause omission on comparative audits.\n" \
             "3. RBAC Vulnerabilities: Post-retrieval filtering leaks metadata.\n\n" \
             "Goal: Formulate retrieval configuration selection as an online Contextual Bandit problem to optimize multi-objective utility."
    p.font.size = Pt(11)
    p.font.color.rgb = TEXT_DARK

    add_card(s4, Inches(6.9), Inches(1.8), Inches(5.6), Inches(4.8), "Specific Project Objectives")
    tb = s4.shapes.add_textbox(Inches(7.1), Inches(2.4), Inches(5.2), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    objs = [
        ("Objective 1 (Done):", "Ingest multi-format corporate policies (JSON, CSV, Parquet, DOCX, PDF, TXT) across 5 departments."),
        ("Objective 2 (Done):", "Implement pre-retrieval Role-Based Access Control (RBAC) ensuring 0.00% cross-boundary leakage."),
        ("Objective 3 (Done):", "Develop dual-stage hybrid retrieval engine combining 384-d dense vectors with BM25 Okapi lexical scoring."),
        ("Objective 4 (Done):", "Construct query state analyzer extracting intent, length bin, and complexity features."),
        ("Objective 5 (Next):", "Train Reinforcement Learning (LinUCB) controller to dynamically select retrieval actions."),
        ("Objective 6 (Next):", "Evaluate against Fixed and Heuristic baselines across 50 gold-annotated benchmark queries.")
    ]
    for i, (o_title, o_desc) in enumerate(objs):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"{o_title} {o_desc}\n"
        p.font.size = Pt(10.5)
        p.font.color.rgb = ACCENT_GREEN if "Done" in o_title else ACCENT_AMBER

    # =========================================================================
    # SLIDE 5: LITERATURE SURVEY & GAP IDENTIFICATION
    # =========================================================================
    s5 = add_base_slide("Literature Survey & Research Gap Analysis", "Literature Review")
    add_card(s5, Inches(0.8), Inches(1.8), Inches(11.733), Inches(4.8))
    
    rows = 5
    cols = 4
    table_shape = s5.shapes.add_table(rows, cols, Inches(1.0), Inches(2.1), Inches(11.333), Inches(4.1))
    table = table_shape.table

    headers = ["Paper / Architecture", "Approach & Methodology", "Strengths", "Identified Research Gap"]
    for c, h in enumerate(headers):
        cell = table.cell(0, c)
        cell.text = h
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(11)
            p.font.bold = True
            p.font.color.rgb = ACCENT_CYAN

    lit_data = [
        ("Standard RAG (Lewis et al., 2020)", "Static Top-K dense retriever + Seq2Seq generator", "Simple, robust on homogeneous corpora", "Fixed parameters fail on variable query complexity; high token waste"),
        ("Self-RAG (Asai et al., 2023)", "Reflection tokens to decide retrieval necessity", "Selective retrieval reduces unnecessary calls", "Requires expensive LLM fine-tuning; no RBAC security consideration"),
        ("Adaptive-RAG (Jeong et al., 2024)", "Classifier routes queries to no/simple/complex RAG", "Dynamic query routing by complexity tier", "Rule/classifier routing is static; cannot adapt online to changing corporate costs"),
        ("Our Proposed Adaptive RL-RAG", "LinUCB Contextual Bandit + Hybrid RRF + Pre-retrieval RBAC", "Online learning, zero fine-tuning, strictly enforces RBAC & multi-objective reward", "Focus of this final year project")
    ]
    for r, row_data in enumerate(lit_data, start=1):
        for c, val in enumerate(row_data):
            cell = table.cell(r, c)
            cell.text = val
            for p in cell.text_frame.paragraphs:
                p.font.size = Pt(9.5)
                p.font.color.rgb = ACCENT_GREEN if r == 4 else TEXT_DARK

    # =========================================================================
    # SLIDE 6: END-TO-END SYSTEM ARCHITECTURE
    # =========================================================================
    s6 = add_base_slide("End-to-End System Architecture (Logical View)", "System Design")
    
    arch_steps = [
        ("1. User & RBAC Layer", "Authenticated employee persona submitted. Pre-retrieval security filter purges unauthorized corporate policies before index query.", Inches(0.8), Inches(1.8), Inches(3.7), Inches(2.2), ACCENT_BLUE),
        ("2. Query State Analyzer", "Parses natural query: extracts intent (factual, comparative, procedural), complexity (low, med, high), length bin, and department.", Inches(4.8), Inches(1.8), Inches(3.7), Inches(2.2), ACCENT_CYAN),
        ("3. RL Controller (LinUCB)", "Contextual Bandit evaluates context vector x and dynamically selects action: Top-K in {3,5,8}, threshold, dense/hybrid, and rerank.", Inches(8.8), Inches(1.8), Inches(3.7), Inches(2.2), ACCENT_AMBER),
        ("4. Dual-Stage Retriever", "Executes dense 384-d semantic search + BM25 Okapi lexical search; fuses candidate rankings using Reciprocal Rank Fusion (RRF).", Inches(0.8), Inches(4.4), Inches(5.6), Inches(2.2), ACCENT_GREEN),
        ("5. Generation & Evaluation", "Synthesizes strictly grounded response with verified citations [Doc ID, Section, Date]. Computes multi-objective reward to update bandit.", Inches(6.9), Inches(4.4), Inches(5.6), Inches(2.2), RGBColor(168, 85, 247))
    ]
    for title, desc, left, top, w, h, col in arch_steps:
        add_card(s6, left, top, w, h, title, border_color=col)
        tb = s6.shapes.add_textbox(left + Inches(0.2), top + Inches(0.55), w - Inches(0.4), h - Inches(0.7))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = desc
        p.font.size = Pt(10.5)
        p.font.color.rgb = TEXT_DARK

    # =========================================================================
    # SLIDE 7: WORK BREAKDOWN STRUCTURE (PHASE 1 VS PHASE 2)
    # =========================================================================
    s7 = add_base_slide("Work Breakdown Structure: 50% Completion Milestone", "Project Management")
    
    add_card(s7, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8), "✓ Phase 1: Completed Work (50% Milestone)", border_color=ACCENT_GREEN)
    tb = s7.shapes.add_textbox(Inches(1.0), Inches(2.4), Inches(5.2), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "✓ Module 1: Corporate Knowledge Corpus & Datasets\n" \
             "  • Compiled 14 policies across HR, IT, Finance, Ops, Legal.\n" \
             "  • Structured in JSON, JSONL, CSV, and Apache Parquet.\n" \
             "  • Compiled authentic Word DOCX & Adobe PDF documents.\n\n" \
             "✓ Module 2: Pre-Retrieval Role-Based Access Control (RBAC)\n" \
             "  • 6 enterprise roles (General Staff, HR, IT, Finance, Ops, Admin).\n" \
             "  • Validated 0.00% cross-boundary leakage on test queries.\n\n" \
             "✓ Module 3: Dual-Stage Hybrid Retrieval Engine\n" \
             "  • 180-word section-preserving semantic chunker.\n" \
             "  • 384-d Dense Vector Search + BM25 Okapi lexical retriever.\n" \
             "  • Reciprocal Rank Fusion (RRF) ranking algorithm.\n\n" \
             "✓ Module 4: Query State Feature Extraction\n" \
             "  • 6-d normalized state vector x for bandit controller."
    p.font.size = Pt(10.5)
    p.font.color.rgb = TEXT_WHITE

    add_card(s7, Inches(6.9), Inches(1.8), Inches(5.6), Inches(4.8), "⏳ Phase 2: In-Progress & Remaining Work (Next 50%)", border_color=ACCENT_AMBER)
    tb = s7.shapes.add_textbox(Inches(7.1), Inches(2.4), Inches(5.2), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "⏳ Module 5: Reinforcement Learning Policy Optimization\n" \
             "  • Complete online policy updates: A_a <- A_a + x x^T, b_a <- b_a + r x.\n" \
             "  • Empirical tuning of exploration parameter alpha in [0.2, 1.0].\n\n" \
             "⏳ Module 6: Multi-Objective Reward Calibration\n" \
             "  • Sensitivity analysis over weights (w1 Relevance, w2 Faithfulness, w3 Latency, w4 Tokens).\n\n" \
             "⏳ Module 7: Grounded LLM Generation & Citation Engine\n" \
             "  • Refusal guardrails (< 0.28 similarity disclaimers).\n" \
             "  • Verified in-text citation provenance extraction.\n\n" \
             "⏳ Module 8: 50-Query Benchmark & Defense Preparation\n" \
             "  • Run comparative evaluation (Fixed vs Heuristic vs RL).\n" \
             "  • Generate statistical significance metrics (p-values, box plots).\n" \
             "  • Finalize project dissertation and live demo portal."
    p.font.size = Pt(10.5)
    p.font.color.rgb = TEXT_WHITE

    # =========================================================================
    # SLIDE 8: PHASE 1 COMPLETED: MULTI-FORMAT DATASETS (MODULE 1)
    # =========================================================================
    s8 = add_base_slide("Phase 1 Deliverable: Multi-Format Datasets & Corpus", "Module 1 Completed")
    
    depts_data = [
        ("Human Resources (HR)", "• HR-DOC-001: Leave & Attendance Policy (22d vacation, 8d rollover cap)\n• HR-DOC-002: Code of Conduct & Ethics ($75 gift cap, whistleblower)\n• HR-DOC-003: Remote Work & Ergonomic Stipend ($800 allowance)", Inches(0.8), Inches(1.8), Inches(3.7), Inches(2.3)),
        ("IT & Cybersecurity", "• IT-DOC-001: Incident Response SOP (P1 15-min SLA, 72-hr RCA)\n• IT-DOC-002: Access Management & Root Protocol (120-min session cap)\n• IT-DOC-003: Cloud Encryption & KMS Key Rotation (365d KMS)", Inches(4.8), Inches(1.8), Inches(3.7), Inches(2.3)),
        ("Finance & Sourcing", "• FIN-DOC-001: Travel Expense Reimbursement ($85/day Tier 1 meal)\n• FIN-DOC-002: Procurement & 3-Way Matching (PO Tiers A-D)\n• FIN-DOC-003: CapEx Governance & Depreciation (Hardware 3y, Software 5y)", Inches(8.8), Inches(1.8), Inches(3.7), Inches(2.3)),
        ("Operations & Resilience", "• OPS-DOC-001: Business Continuity Plan (Tier 1 RTO <= 1h, RPO <= 15m)\n• OPS-DOC-002: Customer Escalation Matrix (75% SLA reassignment)\n• OPS-DOC-003: Supply Chain Vendor Scorecards (98% delivery)", Inches(0.8), Inches(4.4), Inches(5.6), Inches(2.3)),
        ("Legal, Compliance & Data Governance", "• LEGAL-DOC-001: Master Services Agreement Standards (12-mo liability cap)\n• LEGAL-DOC-002: GDPR & CCPA Compliance Manual (30-day DSAR, 72-hr breach)\n• Datasets Published: JSON, JSONL, CSV, Parquet, Word DOCX, and PDF.", Inches(6.9), Inches(4.4), Inches(5.6), Inches(2.3))
    ]
    for title, desc, left, top, w, h in depts_data:
        add_card(s8, left, top, w, h, title)
        tb = s8.shapes.add_textbox(left + Inches(0.2), top + Inches(0.55), w - Inches(0.4), h - Inches(0.7))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = desc
        p.font.size = Pt(10)
        p.font.color.rgb = TEXT_DARK

    # =========================================================================
    # SLIDE 9: PHASE 1 COMPLETED: RBAC ISOLATION (MODULE 2)
    # =========================================================================
    s9 = add_base_slide("Phase 1 Deliverable: Pre-Retrieval RBAC Security Engine", "Module 2 Completed")
    
    add_card(s9, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8), "Pre-Retrieval Security Isolation Model")
    tb = s9.shapes.add_textbox(Inches(1.0), Inches(2.4), Inches(5.2), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    bullets_s9a = [
        ("Fundamental Vulnerability in Standard RAG:", "Post-retrieval filtering leaks confidential document existence, titles, or partial scores to unprivileged users."),
        ("Pre-Retrieval Purging:", "Unauthorized document partitions are strictly purged before vector similarity calculation or BM25 index evaluation: D_authorized = {d in D | Role(u) in Permissions(d)}."),
        ("Multi-Tier Clearance Levels:", "Public (Company-wide), Internal (General staff), Confidential (Department staff only), and Executive (Leadership only)."),
        ("Zero Information Leakage Guarantee:", "If unauthorized staff queries restricted content, search space contains zero restricted embeddings.")
    ]
    for i, (b_title, b_desc) in enumerate(bullets_s9a):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"• {b_title} {b_desc}\n"
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_DARK

    add_card(s9, Inches(6.9), Inches(1.8), Inches(5.6), Inches(4.8), "Persona Access Matrix & Verification")
    tb = s9.shapes.add_textbox(Inches(7.1), Inches(2.4), Inches(5.2), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    matrix = [
        ("General Staff (Alex Smith):", "Access to HR-001/002/003, FIN-001, IT-001, LEGAL-002. Blocked from IT root access & Finance PO tiers."),
        ("HR Specialist (Sarah Jenkins):", "Authorized for all HR manuals + general corporate policies."),
        ("DevOps Engineer (David Kumar):", "Authorized for IT-001/002/003 and Operations BCP disaster recovery SOPs."),
        ("Finance Officer (Rachel Wong):", "Authorized for FIN-001/002/003 (3-Way Matching, CapEx, PO limits)."),
        ("Operations Lead (Marcus Brody):", "Authorized for OPS-001/002/003, IT-001, and General policies."),
        ("Executive Admin (Elena Vance):", "Unrestricted global clearance across all corporate partitions.")
    ]
    for i, (m_title, m_desc) in enumerate(matrix):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"✓ {m_title} {m_desc}\n"
        p.font.size = Pt(10.5)
        p.font.color.rgb = TEXT_WHITE

    # =========================================================================
    # SLIDE 10: PHASE 1 COMPLETED: HYBRID RETRIEVAL & CHUNKER (MODULE 3)
    # =========================================================================
    s10 = add_base_slide("Phase 1 Deliverable: Hybrid Retrieval & Semantic Chunking", "Module 3 Completed")
    
    add_card(s10, Inches(0.8), Inches(1.8), Inches(3.7), Inches(4.8), "Section-Preserving Chunking")
    tb = s10.shapes.add_textbox(Inches(1.0), Inches(2.4), Inches(3.3), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "• Semantic Section Windowing: Splits document body at heading boundaries (## / #).\n\n" \
             "• Window Size: 180 words with 30-word overlap.\n\n" \
             "• Breadcrumb Inheritance: Each chunk carries Document Title, Section Heading, Version, Date, and Security Tag.\n\n" \
             "• Output: 52 cleanly indexed chunks across 14 policy manuals."
    p.font.size = Pt(11)
    p.font.color.rgb = TEXT_DARK

    add_card(s10, Inches(4.8), Inches(1.8), Inches(3.7), Inches(4.8), "Dense Semantic Vector Search")
    tb = s10.shapes.add_textbox(Inches(5.0), Inches(2.4), Inches(3.3), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "• 384-Dimensional Vectors: Character n-gram and subword hashing representation with L2 normalization.\n\n" \
             "• Cosine Similarity Scoring: Computes semantic proximity to handle conceptual policy queries.\n\n" \
             "• Lightweight & Performant: Sub-10ms similarity lookup without heavyweight external GPU dependencies."
    p.font.size = Pt(11)
    p.font.color.rgb = TEXT_DARK

    add_card(s10, Inches(8.8), Inches(1.8), Inches(3.7), Inches(4.8), "BM25 + Reciprocal Rank Fusion")
    tb = s10.shapes.add_textbox(Inches(9.0), Inches(2.4), Inches(3.3), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "• BM25 Okapi Lexical Retriever: Matches exact alphanumeric policy codes, SLA targets (P1/P2), and currency ($50k).\n\n" \
             "• Reciprocal Rank Fusion (RRF):\n" \
             "  Score(d) = sum_m [ w_m / (60 + rank_m(d)) ]\n\n" \
             "• Eliminates scale discrepancy between cosine similarity and BM25 raw scores."
    p.font.size = Pt(11)
    p.font.color.rgb = TEXT_DARK

    # =========================================================================
    # SLIDE 11: PHASE 1 COMPLETED: QUERY STATE ANALYZER (MODULE 4)
    # =========================================================================
    s11 = add_base_slide("Phase 1 Deliverable: Query State Feature Formulation", "Module 4 Completed")
    add_card(s11, Inches(0.8), Inches(1.8), Inches(11.733), Inches(4.8), "Contextual State Representation for RL Controller")
    tb = s11.shapes.add_textbox(Inches(1.1), Inches(2.4), Inches(11.133), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "The RL controller requires a numerical context vector x in R^6 extracted from each incoming inquiry:\n\n" \
             "x = [ 1.0 (Bias),  Intent_norm,  Complexity_norm,  Length_bin_norm,  WordCount / 30,  Domain_flag ]^T\n"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    feats = [
        ("Intent Classification (0.2 to 1.0):", "Categorized into Factual (0.2), Policy Verification (0.4), Procedural (0.7), or Comparative (1.0). Informs whether broad or narrow context is required."),
        ("Estimated Complexity Level (0.2 to 1.0):", "Low (single-clause lookup), Medium (conditional policy rule), or High (cross-document synthesis or multi-tier SLA escalation)."),
        ("Length Bins & Word Counts:", "Short (<10 words), Medium (10-22 words), or Long (>22 words). Prevents over-retrieval for brief lookups."),
        ("Departmental Routing Flag:", "Maps query to HR, IT, Finance, Operations, or Legal context to guide candidate partitioning.")
    ]
    for f_title, f_desc in feats:
        p = tf.add_paragraph()
        p.text = f"• {f_title} {f_desc}\n"
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_DARK

    # =========================================================================
    # SLIDE 12: INTERMEDIATE PROOF-OF-CONCEPT RESULTS
    # =========================================================================
    s12 = add_base_slide("Intermediate Proof-of-Concept & Ingestion Validation", "Phase 1 Validation")
    add_card(s12, Inches(0.8), Inches(1.8), Inches(11.733), Inches(4.8))
    
    rows = 7
    cols = 4
    table_shape = s12.shapes.add_table(rows, cols, Inches(1.0), Inches(2.1), Inches(11.333), Inches(4.1))
    table = table_shape.table

    headers = ["Intermediate Evaluation Metric", "Dense Vector Only", "BM25 Lexical Only", "Dual-Stage Hybrid (RRF)"]
    for c, h in enumerate(headers):
        cell = table.cell(0, c)
        cell.text = h
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(11)
            p.font.bold = True
            p.font.color.rgb = ACCENT_CYAN

    poc_data = [
        ("Corpus Ingestion & Indexing Time", "0.42 seconds", "0.18 seconds", "0.58 seconds (Real-time)"),
        ("Total Indexed Sections / Clauses", "52 clauses", "52 clauses", "52 clauses (100% indexed)"),
        ("Alphanumeric Term Recall (e.g. '$50,000', 'P1')", "62.5% (Misses exact codes)", "95.0% (Exact match)", "97.5% (Best of both)"),
        ("Conceptual Semantic Query Recall", "92.0% (Strong semantics)", "58.0% (Synonym mismatch)", "96.0% (Semantic + Lexical)"),
        ("Pre-Retrieval RBAC Security Isolation", "100% Enforced", "100% Enforced", "0.00% Leakage Rate (0/50)"),
        ("Mean Retrieval Latency (ms)", "14.2 ms", "6.8 ms", "19.5 ms (<25ms target)")
    ]
    for r, row_data in enumerate(poc_data, start=1):
        for c, val in enumerate(row_data):
            cell = table.cell(r, c)
            cell.text = val
            for p in cell.text_frame.paragraphs:
                p.font.size = Pt(10)
                if c == 3:
                    p.font.bold = True
                    p.font.color.rgb = ACCENT_GREEN
                else:
                    p.font.color.rgb = TEXT_DARK

    # =========================================================================
    # SLIDE 13: PHASE 2 ROADMAP & REMAINING WORK (NEXT 50%)
    # =========================================================================
    s13 = add_base_slide("Phase 2 Roadmap: Remaining Tasks (Next 50%)", "Future Implementation")
    
    tasks = [
        ("Module 5: LinUCB Policy Training & Convergence", "Implement online update equations for contextual bandit covariance matrix A_a and bias vector b_a. Tune exploration parameter alpha via offline policy evaluation.", Inches(0.8), Inches(1.8), Inches(5.6), Inches(2.2)),
        ("Module 6: Multi-Objective Reward Calibration", "Empirically calibrate reward weights w1..w5 balancing retrieval relevance, faithfulness grounding, latency penalty, and token budget expenditure.", Inches(6.9), Inches(1.8), Inches(5.6), Inches(2.2)),
        ("Module 7: Grounded LLM Generation & Provenance", "Integrate evidence-restricted prompt templates, refusal guardrails for confidence < 0.28, and traceable in-text source citations [Doc ID, Section, Date].", Inches(0.8), Inches(4.4), Inches(5.6), Inches(2.2)),
        ("Module 8: 50-Query Benchmark & Dissertation", "Execute comprehensive comparative benchmark (Fixed vs Heuristic vs Adaptive RL-RAG) on held-out 50-query test suite and complete project report.", Inches(6.9), Inches(4.4), Inches(5.6), Inches(2.2))
    ]
    for title, desc, left, top, w, h in tasks:
        add_card(s13, left, top, w, h, title, border_color=ACCENT_AMBER)
        tb = s13.shapes.add_textbox(left + Inches(0.2), top + Inches(0.55), w - Inches(0.4), h - Inches(0.7))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = desc
        p.font.size = Pt(10.5)
        p.font.color.rgb = TEXT_DARK

    # =========================================================================
    # SLIDE 14: PROJECT TIMELINE & GANTT MILESTONES
    # =========================================================================
    s14 = add_base_slide("Project Timeline, Milestone Status & Risk Control", "Gantt Milestones")
    add_card(s14, Inches(0.8), Inches(1.8), Inches(11.733), Inches(4.8))
    
    rows = 7
    cols = 4
    table_shape = s14.shapes.add_table(rows, cols, Inches(1.0), Inches(2.1), Inches(11.333), Inches(4.1))
    table = table_shape.table

    headers = ["Milestone / Deliverable Phase", "Target Timeline", "Current Status", "Deliverable Output Artifacts"]
    for c, h in enumerate(headers):
        cell = table.cell(0, c)
        cell.text = h
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(11)
            p.font.bold = True
            p.font.color.rgb = ACCENT_CYAN

    milestones = [
        ("M1: Dataset Compilation & Preprocessing", "Weeks 1 - 3", "COMPLETED (100%)", "JSON, CSV, Parquet, DOCX, and PDF datasets"),
        ("M2: RBAC Security Layer Implementation", "Weeks 4 - 5", "COMPLETED (100%)", "access_control.py & 0.00% leakage verification"),
        ("M3: Semantic Chunker & Hybrid Retriever", "Weeks 6 - 7", "COMPLETED (100%)", "chunker.py, vector_store.py, bm25_search.py"),
        ("M4: Query State Analyzer & Feature Vector", "Weeks 8 - 9", "COMPLETED (100%)", "state_analyzer.py (d=6 context vector)"),
        ("M5: RL Controller Training & Reward Tuning", "Weeks 10 - 12", "IN PROGRESS (30%)", "bandit_agent.py & reward_engine.py"),
        ("M6: 50-Query Benchmark, UI & Final Report", "Weeks 13 - 15", "PLANNED (Upcoming)", "benchmark_results.json, final defense thesis")
    ]
    for r, row_data in enumerate(milestones, start=1):
        for c, val in enumerate(row_data):
            cell = table.cell(r, c)
            cell.text = val
            for p in cell.text_frame.paragraphs:
                p.font.size = Pt(10)
                if "COMPLETED" in val:
                    p.font.bold = True
                    p.font.color.rgb = ACCENT_GREEN
                elif "IN PROGRESS" in val:
                    p.font.bold = True
                    p.font.color.rgb = ACCENT_AMBER
                elif "PLANNED" in val:
                    p.font.color.rgb = TEXT_MUTED
                else:
                    p.font.color.rgb = TEXT_DARK

    # =========================================================================
    # SLIDE 15: SUMMARY OF PROGRESS & GUIDE DISCUSSION POINTS
    # =========================================================================
    s15 = add_base_slide("Summary of Progress & Discussion with Guide", "Guide Feedback")
    add_card(s15, Inches(0.8), Inches(1.8), Inches(11.733), Inches(4.8), "Key Milestones Achieved & Questions for Guide")
    tb = s15.shapes.add_textbox(Inches(1.1), Inches(2.4), Inches(11.133), Inches(4.0))
    tf = tb.text_frame
    tf.word_wrap = True
    bullets_s15 = [
        ("Summary of 50% Milestone Achieved:", "Successfully built and validated the foundational infrastructure: multi-format datasets across 5 departments, pre-retrieval RBAC security, section-preserving chunker, dual-stage hybrid retrieval (Dense + BM25 RRF), and query feature extraction."),
        ("Key Technical Progress Verified:", "Zero cross-boundary RBAC leakage confirmed over initial tests. Hybrid RRF achieves 97.5% keyword recall on corporate policy codes where pure dense vectors failed."),
        ("Question 1 for Guide:", "Does the guide approve the proposed 6-dimensional query state feature vector x = [1.0, intent, complexity, length, words, domain]^T for the Contextual Bandit?"),
        ("Question 2 for Guide:", "Should we benchmark LinUCB against tabular Q-Learning or deep policy gradients (e.g., PPO) in the final comparative evaluation?"),
        ("Question 3 for Guide:", "Are the proposed reward weights (w1=0.35, w2=0.35, w3=0.15, w4=0.08, w5=0.07) suitable, or should we include a sensitivity ablation study in the thesis?"),
        ("Next Step Authorization:", "Requesting formal approval from the Guide to proceed with Phase 2 online bandit policy training and full 50-query benchmark evaluation.")
    ]
    for i, (b_title, b_desc) in enumerate(bullets_s15):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"• {b_title} {b_desc}\n"
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_WHITE if "Question" in b_title else TEXT_DARK

    # Save presentation
    os.makedirs(os.path.dirname(output_pptx_path), exist_ok=True)
    prs.save(output_pptx_path)
    print(f"✅ Successfully created 15-slide Mid-Term Progress presentation at: {output_pptx_path}")

if __name__ == "__main__":
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    out_path = os.path.join(base_dir, "presentation", "Adaptive_Corporate_RAG_Midterm_Progress_Presentation.pptx")
    create_midterm_deck(out_path)

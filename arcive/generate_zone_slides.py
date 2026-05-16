"""
generate_zone_slides.py  — AIGEN Presentation Zone Expander
============================================================
Expands slides 5 (Phase 1) and 8 (Phase 2) into clean, readable per-zone
slides with concrete data-transformation examples.

New slides inserted:
  After slide 4  → 9 Phase 1 slides (1 overview + 4 zones + 4 walkthroughs)
  After slide 8  → 11 Phase 2 slides (1 overview + 6 zones + 4 walkthroughs)

Run:  py -3.12 generate_zone_slides.py
"""

import copy
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

SRC = r"AIGEN_Jury_Presentation_Final.pptx"
DST = r"AIGEN_Jury_Presentation_v2_zones.pptx"

SLIDE_W = Inches(13.33)
SLIDE_H = Inches(7.5)

# ── colour helpers ────────────────────────────────────────────────────────────

def rgb(h):
    h = h.lstrip("#")
    return RGBColor(int(h[0:2],16), int(h[2:4],16), int(h[4:6],16))

# ── primitive drawing helpers ─────────────────────────────────────────────────

def add_rect(slide, x, y, w, h, fill_h, border_h=None, bw=1.5):
    """Add a filled rectangle. x/y/w/h in inches."""
    s = slide.shapes.add_shape(1,
        Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid()
    s.fill.fore_color.rgb = rgb(fill_h)
    if border_h:
        s.line.color.rgb = rgb(border_h)
        s.line.width = Pt(bw)
    else:
        s.line.fill.background()
    return s


def add_textbox(slide, text, x, y, w, h,
                sz=12, bold=False, italic=False,
                color="1e293b", align=PP_ALIGN.LEFT,
                font="Calibri", wrap=True):
    """Add a plain textbox."""
    tb = slide.shapes.add_textbox(
        Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = wrap
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(sz)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = rgb(color)
    run.font.name = font
    return tb


def set_rect_text(shape, lines, sz=10, color="ffffff",
                  bold=True, align=PP_ALIGN.CENTER, font="Calibri"):
    """Set text on an existing shape (rectangle with text frame)."""
    tf = shape.text_frame
    tf.word_wrap = True
    # clear
    for _ in range(len(tf.paragraphs) - 1):
        p = tf.paragraphs[-1]
        p._p.getparent().remove(p._p)
    p0 = tf.paragraphs[0]
    p0.alignment = align
    p0.clear()
    if isinstance(lines, str):
        lines = lines.split("\n")
    for i, line in enumerate(lines):
        if i == 0:
            run = p0.add_run()
        else:
            from pptx.oxml.ns import qn
            from lxml import etree
            br = etree.SubElement(p0._p, qn('a:br'))
            run = p0.add_run()
        run.text = line
        run.font.size = Pt(sz)
        run.font.bold = bold
        run.font.color.rgb = rgb(color)
        run.font.name = font


def add_labeled_box(slide, header, body_lines, x, y, w, h,
                    hdr_fill="0f172a", body_fill="f0f9ff",
                    body_border="bae6fd",
                    hdr_sz=11, body_sz=9.5,
                    body_color="1e3a5f", mono=True):
    """Header strip + body content box stacked."""
    HH = 0.28                       # header height
    s_hdr = add_rect(slide, x, y, w, HH, hdr_fill)
    set_rect_text(s_hdr, header, sz=hdr_sz, color="ffffff", bold=True)

    s_body = add_rect(slide, x, y+HH, w, h-HH, body_fill, body_border, 1)
    body_str = "\n".join(body_lines) if isinstance(body_lines, list) else body_lines
    fn = "Courier New" if mono else "Calibri"
    add_textbox(slide, body_str,
                x+0.07, y+HH+0.04, w-0.14, h-HH-0.06,
                sz=body_sz, color=body_color, font=fn)
    return s_hdr, s_body


# ── slide-level helpers ───────────────────────────────────────────────────────

def blank_slide(prs):
    return prs.slides.add_slide(prs.slide_layouts[0])


def header_bar(slide, title, subtitle, accent="0f172a"):
    """Full-width top banner."""
    add_rect(slide, 0.0, 0.0, 13.33, 0.75, accent)
    add_textbox(slide, title,    0.25, 0.04, 12.8, 0.38,
                sz=20, bold=True, color="ffffff", align=PP_ALIGN.LEFT)
    add_textbox(slide, subtitle, 0.25, 0.45, 12.8, 0.28,
                sz=11, italic=True, color="a5f3fc", align=PP_ALIGN.LEFT)


def _move_slide(prs, old_idx, new_idx):
    lst = prs.slides._sldIdLst
    items = list(lst)
    el = items[old_idx]
    lst.remove(el)
    lst.insert(new_idx, el)


# ── OVERVIEW SLIDE ────────────────────────────────────────────────────────────

def make_overview_slide(prs, title, subtitle, zones, note, accent="0f172a"):
    slide = blank_slide(prs)
    header_bar(slide, title, subtitle, accent)

    n = len(zones)
    chip_w = 12.7 / n
    start_x = 0.3

    for i, (name, detail, col) in enumerate(zones):
        x = start_x + i * chip_w
        # coloured chip header
        s = add_rect(slide, x + 0.04, 0.85, chip_w - 0.1, 0.35, col)
        set_rect_text(s, name.split("\n"), sz=10, color="ffffff", bold=True)
        # detail box
        add_rect(slide, x + 0.04, 1.22, chip_w - 0.1, 1.6, "f8fafc", "e2e8f0", 0.8)
        add_textbox(slide, detail,
                    x + 0.1, 1.26, chip_w - 0.2, 1.52,
                    sz=9, color="334155", font="Calibri")

    # note strip
    add_rect(slide, 0.2, 2.95, 12.9, 0.38, "fef2f2", "ef4444", 1)
    add_textbox(slide, "⚠  " + note,
                0.35, 2.97, 12.6, 0.34,
                sz=10, italic=True, color="b91c1c")

    return slide


# ── ZONE DETAIL SLIDE ─────────────────────────────────────────────────────────

def make_zone_slide(prs, title, subtitle, sections, accent="0f172a"):
    slide = blank_slide(prs)
    header_bar(slide, title, subtitle, accent)

    n = len(sections)
    avail = 6.55          # inches from y=0.85 to bottom at 7.4
    gap = 0.08
    box_h = (avail - gap * (n - 1)) / n

    for i, sec in enumerate(sections):
        y = 0.85 + i * (box_h + gap)
        hf = sec.get("hdr_fill", accent)
        bf = sec.get("fill", "f0f9ff")
        bb = sec.get("border", "bae6fd")
        bc = sec.get("body_color", "1e3a5f")
        mono = sec.get("mono", True)
        add_labeled_box(slide,
                        sec["heading"],
                        sec["body"],
                        0.2, y, 12.9, box_h,
                        hdr_fill=hf, body_fill=bf, body_border=bb,
                        body_color=bc, mono=mono,
                        hdr_sz=11, body_sz=9.5 if n <= 3 else 9)

    return slide


# ── WALKTHROUGH SLIDE ─────────────────────────────────────────────────────────

def make_walkthrough_slide(prs, title, subtitle, steps, accent="1e3a5f"):
    slide = blank_slide(prs)
    header_bar(slide, title, subtitle, accent)

    n = len(steps)
    avail = 6.55
    gap = 0.05
    step_h = (avail - gap * (n - 1)) / n

    for i, (label, data, col) in enumerate(steps):
        y = 0.85 + i * (step_h + gap)
        # left badge
        s = add_rect(slide, 0.2, y, 2.3, step_h, col)
        set_rect_text(s, label.split("\n"), sz=9, color="ffffff", bold=True,
                      align=PP_ALIGN.LEFT)
        # data box
        add_rect(slide, 2.55, y, 10.6, step_h, "f0f9ff", "bae6fd", 0.75)
        add_textbox(slide, data,
                    2.63, y + 0.03, 10.45, step_h - 0.06,
                    sz=9, color="1e3a5f", font="Courier New")

    return slide


# ── DATA ──────────────────────────────────────────────────────────────────────

P1_OVERVIEW = dict(
    title    = "Phase 1 — Build Time: Zone-by-Zone Overview",
    subtitle = "One-time execution · human context drives AI · AI generates all code/infra/tests · nothing runs at runtime",
    accent   = "1e293b",
    zones = [
        ("Zone 1\nHuman Context",
         "JSON Manifest\nLineage Doc\nTarget Schemas",
         "0f172a"),
        ("Zone 2\nPre-Processing",
         "Structured Parser\nAI Vision & Audio\nPipelineSpec Normaliser",
         "0369a1"),
        ("Zone 3\nAI Cognitive Core",
         "Intent Parser (GPT-4o)\nRule Extraction\nCode Synthesis",
         "7e22ce"),
        ("Zone 4\nExecutables",
         "Infra Generator (Terraform)\nCI/CD Generator\nPipeline + PySpark Gen",
         "047857"),
    ],
    note = "Transformation rules are NEITHER defined NOR inputted in Zone 1. Humans only provide business goals.",
)

P1_ZONES = [
    dict(
        title    = "Phase 1 — Zone 1: Human Context Inputs",
        subtitle = "What a human provides before the system starts · no rules, no code — only business goals",
        accent   = "0f172a",
        sections = [
            dict(
                heading  = "① JSON Manifest  —  hints, preferences, routing targets  (NO rules included)",
                body     = [
                    '{"source": "event_hubs/orders",   "sink": "synapse/orders_clean",',
                    ' "mode":   "streaming",           "schema_version": "2.1",',
                    ' "target_schema": "schemas/orders_v2.json"}',
                    "",
                    "← Contains ONLY routing intent.  Transformation rules are not here.",
                ],
                hdr_fill = "0f172a", fill = "f8fafc", border = "cbd5e1",
            ),
            dict(
                heading  = "② Lineage Document  —  business requirements in plain English",
                body     = [
                    '"Flatten the items array so each SKU becomes its own row."',
                    '"Convert epoch-millisecond ts field to UTC ISO-8601 datetime."',
                    '"Drop all rows where status equals CANCELLED."',
                    "",
                    "Format:  Word / Excel / PDF · Whiteboard photo · Voice memo",
                ],
                hdr_fill = "0369a1", fill = "f0f9ff", border = "bae6fd",
            ),
            dict(
                heading  = "③ Target Output Schema  —  what a valid output row must look like",
                body     = [
                    '{"order_id":"string", "sku":"string", "qty":"integer",',
                    ' "ts":"datetime-utc", "status":"string"}',
                    "",
                    "← Used by Zone 4 generators to scaffold unit tests automatically.",
                ],
                hdr_fill = "047857", fill = "ecfdf5", border = "a7f3d0",
            ),
        ],
    ),
    dict(
        title    = "Phase 1 — Zone 2: Pre-Processing (Parsers & Normaliser)",
        subtitle = "Converts mixed-format human inputs into a single unified PipelineSpec object — rules still not resolved",
        accent   = "0369a1",
        sections = [
            dict(
                heading  = "Structured Parser  (json + pydantic + python-docx / pdfplumber)",
                body     = [
                    "Input:   manifest.json  +  lineage.docx",
                    "Output:  typed Python dict:",
                    "         { source:'event_hubs', mode:'streaming', schema_version:'2.1' }",
                    "         lineage_text: 'Flatten items array. Convert epoch... Drop CANCELLED.'",
                ],
                hdr_fill = "0369a1", fill = "f0f9ff", border = "bae6fd",
            ),
            dict(
                heading  = "AI Vision & Audio Parser  (Azure Speech-to-Text · Azure OCR · Image analysis)",
                body     = [
                    "Input A:  whiteboard.jpg  → OCR extracts handwritten notes",
                    "Input B:  voice-memo.mp4  → Speech-to-Text transcribes requirements",
                    "Output:   same lineage_text string, appended to structured parser output",
                    "          'Flatten the items array so each SKU becomes its own row...'",
                ],
                hdr_fill = "7e22ce", fill = "faf5ff", border = "e9d5ff",
            ),
            dict(
                heading  = "PipelineSpec Normaliser  —  unified internal state object ready for Zone 3",
                body     = [
                    "Merges:   hints + schema tags from manifest",
                    "          raw lineage_text from ALL parsers (text, OCR, audio)",
                    "",
                    "Produces: PipelineSpec(source='event_hubs', sink='synapse', mode='streaming',",
                    "                       schema_version='2.1', lineage_text='...')",
                    "Note:     transformation rules are STILL not resolved at this point.",
                ],
                hdr_fill = "047857", fill = "ecfdf5", border = "a7f3d0",
            ),
        ],
    ),
    dict(
        title    = "Phase 1 — Zone 3: AI Cognitive Core  (GPT-4o, two-pass)",
        subtitle = "Only zone using Generative AI · reads PipelineSpec · outputs GenerationPlan + executable code primitives",
        accent   = "7e22ce",
        sections = [
            dict(
                heading  = "Pass 1 — Intent Parser: lineage_text → GenerationPlan",
                body     = [
                    "Input:    PipelineSpec.lineage_text",
                    "          'Flatten items. Convert epoch ts. Drop CANCELLED.'",
                    "",
                    "Output:   GenerationPlan {",
                    "            mode: 'streaming',  target_engine: 'databricks',",
                    "            infra_needed: ['event_hubs','synapse'],",
                    "            pipeline_type: 'airflow_dag' }",
                ],
                hdr_fill = "7e22ce", fill = "faf5ff", border = "e9d5ff",
            ),
            dict(
                heading  = "Pass 2a — Rule Extraction: lineage_text → Transformation Primitives",
                body     = [
                    "Input:  lineage_text  +  GenerationPlan",
                    "",
                    "Output: typed rule primitives:",
                    "  { op:'explode',     field:'items'                       }",
                    "  { op:'timestamp',   field:'ts',   unit:'epoch_ms'       }",
                    "  { op:'filter_drop', field:'status', value:'CANCELLED'   }",
                ],
                hdr_fill = "6d28d9", fill = "faf5ff", border = "c4b5fd",
            ),
            dict(
                heading  = "Pass 2b — Code Synthesis: Primitives → Executable PySpark",
                body     = [
                    'df = df.withColumn("items",  F.explode(col("payload.items")))',
                    'df = df.withColumn("ts",     F.to_utc_timestamp(',
                    '                   F.from_unixtime(F.col("payload.ts")/1000),"UTC"))',
                    'df = df.filter(F.col("status") != "CANCELLED")',
                ],
                hdr_fill = "1e1b4b", fill = "1e1b4b", border = "6d28d9",
                body_color = "c4b5fd",
            ),
        ],
    ),
    dict(
        title    = "Phase 1 — Zone 4: Executable Artifact Generators",
        subtitle = "No AI here · deterministic templates · GenerationPlan drives all output · assembled into deployment bundle",
        accent   = "047857",
        sections = [
            dict(
                heading  = "Infra Generator  →  Terraform  (main.tf + modules/)",
                body     = [
                    "Reads:   infra_needed: ['event_hubs','synapse']  from GenerationPlan",
                    "Writes:  main.tf · modules/event_hubs.tf · modules/synapse.tf",
                    "         Variables, tags, SKU sizes auto-populated from manifest.",
                ],
                hdr_fill = "047857", fill = "ecfdf5", border = "a7f3d0",
            ),
            dict(
                heading  = "CI/CD Generator  →  azure-pipelines.yaml  (dev → staging → prod)",
                body     = [
                    "Reads:   pipeline_type, stages from GenerationPlan",
                    "Writes:  azure-pipelines.yaml with 3-stage promotion gates",
                    "         Automated unit-test run before each promotion.",
                ],
                hdr_fill = "047857", fill = "ecfdf5", border = "a7f3d0",
            ),
            dict(
                heading  = "Pipeline Generator  →  Airflow DAG / ADF JSON",
                body     = [
                    "mode=streaming → dag_{id}.py  (Airflow Databricks operator)",
                    "mode=batch     → pipeline_{id}.json  (ADF pipeline definition)",
                ],
                hdr_fill = "047857", fill = "ecfdf5", border = "a7f3d0",
            ),
            dict(
                heading  = "PySpark Code Generator  →  transform.py + jupyter_tests.ipynb  → Git PR / Zip",
                body     = [
                    "Wraps synthesised PySpark in production module  transform.py",
                    "Generates  jupyter_tests.ipynb  using target_schema for unit tests",
                    "All assets bundled → Git PR opened automatically  OR  zip artefact",
                ],
                hdr_fill = "065f46", fill = "064e3b", border = "34d399",
                body_color = "34d399",
            ),
        ],
    ),
]

P1_WALKTHROUGHS = [
    dict(
        title    = "Phase 1 Walkthrough — Batch CSV Pipeline (Sales Aggregation)",
        subtitle = "Input: CSV blob drop · Output: partitioned Synapse table · end-to-end data at each step",
        accent   = "1e3a5f",
        steps = [
            ("Z1 — Manifest",
             '{"source":"blob/sales","sink":"synapse/sales_clean","mode":"batch"}',
             "0f172a"),
            ("Z1 — Lineage Doc",
             '"Aggregate daily_sales by region. Round revenue to 2 decimal places."',
             "0f172a"),
            ("Z2 — Struct. Parser",
             "PipelineSpec(source='blob', mode='batch',\n  lineage_text='Aggregate daily_sales by region. Round revenue...')",
             "0369a1"),
            ("Z3 — Intent Parser",
             "GenerationPlan(engine='synapse', pipeline_type='adf', infra=['blob','synapse'])",
             "7e22ce"),
            ("Z3 — Rule Primitives",
             "[{op:'groupby', fields:['region']}, {op:'round', field:'revenue', dp:2}]",
             "6d28d9"),
            ("Z3 — Code Synth.",
             "df.groupBy('region').agg(F.round(F.sum('revenue'), 2).alias('revenue'))",
             "6d28d9"),
            ("Z4 — Generators",
             "pipeline_sales_v1.json + main.tf (Blob+Synapse) + azure-pipelines.yaml",
             "047857"),
            ("Z4 — Bundle",
             "transform_sales.py + jupyter_tests.ipynb → Git PR opened → CI passes → deployed to dev",
             "065f46"),
        ],
    ),
    dict(
        title    = "Phase 1 Walkthrough — Streaming Orders Pipeline (Kafka → Synapse)",
        subtitle = "Input: Event Hubs streaming · Output: Databricks Structured Streaming job · end-to-end",
        accent   = "1e3a5f",
        steps = [
            ("Z1 — Manifest",
             '{"source":"event_hubs/orders","sink":"synapse/orders_clean","mode":"streaming","schema_version":"2.1"}',
             "0f172a"),
            ("Z1 — Lineage Doc",
             '"Flatten items[]. Convert epoch ms ts → UTC ISO-8601. Drop status=CANCELLED."',
             "0f172a"),
            ("Z2 — Struct. Parser",
             "PipelineSpec(source='event_hubs', mode='streaming', schema_ver='2.1',\n  lineage_text='Flatten items. Convert epoch...')",
             "0369a1"),
            ("Z3 — Intent Parser",
             "GenerationPlan(engine='databricks', pipeline_type='airflow_dag',\n  infra=['event_hubs','synapse'])",
             "7e22ce"),
            ("Z3 — Rule Primitives",
             "[{op:'explode',field:'items'}, {op:'timestamp',field:'ts',unit:'epoch_ms'},\n {op:'filter_drop',field:'status',value:'CANCELLED'}]",
             "6d28d9"),
            ("Z3 — Code Synth.",
             "df.withColumn('items',explode('payload.items'))\n  .withColumn('ts',to_utc_timestamp(from_unixtime(col('ts')/1000),'UTC'))\n  .filter(col('status')!='CANCELLED')",
             "6d28d9"),
            ("Z4 — Generators",
             "dag_orders_v1.py + main.tf (Event Hubs+Synapse) + azure-pipelines.yaml",
             "047857"),
            ("Z4 — Bundle",
             "transform_orders.py + jupyter_tests.ipynb → Git PR → CI passes → Databricks job deployed",
             "065f46"),
        ],
    ),
    dict(
        title    = "Phase 1 Walkthrough — OCR Invoice Ingestion Pipeline",
        subtitle = "Input: scanned PDF invoices in Blob · Output: structured fields in Azure SQL",
        accent   = "1e3a5f",
        steps = [
            ("Z1 — Manifest",
             '{"source":"blob/invoices","sink":"sql/invoices_clean","mode":"batch","input_type":"image"}',
             "0f172a"),
            ("Z1 — Lineage Doc\n  (voice note)",
             '"Extract vendor name, total amount, and invoice date from each scanned PDF."',
             "0f172a"),
            ("Z2 — Audio Parser",
             "Azure Speech-to-Text transcribes voice note:\n→ lineage_text: 'Extract vendor name, total amount, invoice date...'",
             "0369a1"),
            ("Z3 — Intent Parser",
             "GenerationPlan(engine='pandas', pipeline_type='adf', input_type='ocr',\n  infra=['blob','azure_doc_intelligence','azure_sql'])",
             "7e22ce"),
            ("Z3 — Rule Primitives",
             "[{op:'extract_field','vendor'},{op:'parse_date','date'},{op:'cast_decimal','amount'}]",
             "6d28d9"),
            ("Z3 — Code Synth.",
             "df['date']   = pd.to_datetime(df['date'])\ndf['amount'] = df['amount'].astype(float)",
             "6d28d9"),
            ("Z4 — Generators",
             "pipeline_invoices.json + Terraform: Blob+Doc Intelligence+SQL + azure-pipelines.yaml",
             "047857"),
            ("Z4 — Bundle",
             "transform_invoices.py + jupyter_tests.ipynb → Git PR → CI → deployed to dev",
             "065f46"),
        ],
    ),
    dict(
        title    = "Phase 1 Walkthrough — Voice / Audio Call Analytics Pipeline",
        subtitle = "Input: call-centre recordings in Blob · Output: sentiment + transcript table in Synapse",
        accent   = "1e3a5f",
        steps = [
            ("Z1 — Manifest",
             '{"source":"blob/calls","sink":"synapse/call_analytics","mode":"batch","input_type":"audio"}',
             "0f172a"),
            ("Z1 — Lineage Doc",
             '"Transcribe each call. Score sentiment. Flag calls with sentiment score < -0.4."',
             "0f172a"),
            ("Z2 — Audio Parser",
             "Azure Speech-to-Text: call_001.mp4 → transcript: 'My order never arrived...'\nconfidence: 0.96",
             "0369a1"),
            ("Z3 — Intent Parser",
             "GenerationPlan(engine='pandas', pipeline_type='adf',\n  enrichment='sentiment', infra=['blob','speech_sdk','synapse'])",
             "7e22ce"),
            ("Z3 — Rule Primitives",
             "[{op:'transcribe'},{op:'sentiment_score'},{op:'filter_flag',threshold:-0.4}]",
             "6d28d9"),
            ("Z3 — Code Synth.",
             "df['sentiment'] = df['transcript'].apply(azure_sentiment)\ndf['flagged']   = df['sentiment'] < -0.4",
             "6d28d9"),
            ("Z4 — Generators",
             "pipeline_calls_v1.json + Terraform: Blob+Speech SDK+Synapse + azure-pipelines.yaml",
             "047857"),
            ("Z4 — Bundle",
             "transform_calls.py + jupyter_tests.ipynb (mock Speech API) → Git PR → CI → dev",
             "065f46"),
        ],
    ),
]

# ─────────────────────────────────────────────────────────────────────────────
# PHASE 2
# ─────────────────────────────────────────────────────────────────────────────

P2_OVERVIEW = dict(
    title    = "Phase 2 — Run Time: Zone-by-Zone Overview",
    subtitle = "Triggered by data · executes Phase 1 generated code · NO AI · NO manifest · NO code generation",
    accent   = "0f766e",
    zones = [
        ("Zone 1\nReal Data Arrives",    "Event Hubs · Blob\nREST API · SQL CDC\nService Bus",        "0f172a"),
        ("Zone 2\nFederated Adapters",   "Per-source Python parsers\nschema validation\nDLQ on error", "0369a1"),
        ("Zone 3\nCanonical Envelope",   "Unified JSON structure\nall sources look identical\nto transform engine", "1e3a8a"),
        ("Zone 4\nTransformation",       "Databricks streaming\nSynapse batch\nSQL-only path",         "6d28d9"),
        ("Zone 5\nValidation",           "Row count · Schema\nDLQ alert check",                        "0f766e"),
        ("Zone 6\nSinks",                "Synapse · SQL DB\nBlob · Event Hubs · SFTP",                 "047857"),
        ("Zone 7\nObservability",        "Purview lineage\nAzure Monitor alerts",                      "1e3a5f"),
    ],
    note = "Phase 2 contains: NO manifest files · NO Azure OpenAI calls · NO code generators · NO AI core.",
)

P2_ZONES = [
    dict(
        title    = "Phase 2 — Zone 1: Real Data Arrives",
        subtitle = "Five source adapters · generated & deployed by Phase 1 · each fires independently",
        accent   = "0f766e",
        sections = [
            dict(
                heading  = "Azure Event Hubs  (Kafka-compatible · continuous stream · confluent-kafka-py)",
                body     = [
                    'Raw Kafka message:',
                    '{"id":"A123","customer_id":"C99",',
                    ' "items":[{"sku":"X1","qty":2},{"sku":"X2","qty":1}],',
                    ' "ts":"1705312200000","status":"ACTIVE"}',
                ],
                hdr_fill = "0f766e", fill = "f0fdfa", border = "0d9488",
            ),
            dict(
                heading  = "Azure Blob Storage  (batch file drop · Event Grid trigger · pandas/pyarrow)",
                body     = [
                    "File lands:  sales_2024-01-15.csv",
                    "id,region,revenue,date",
                    "1,South,142500.00,2024-01-15",
                    "2,North,98200.50,2024-01-15",
                ],
                hdr_fill = "0f766e", fill = "f0fdfa", border = "0d9488",
            ),
            dict(
                heading  = "REST API / Azure SQL CDC / Service Bus",
                body     = [
                    "REST:  GET /orders?page=1  → paginated JSON  (httpx + APIM auth)",
                    "CDC:   Debezium change event from SQL:",
                    '       {"op":"u","before":{"status":"PENDING"},"after":{"status":"ACTIVE"}}',
                    "SBus:  push subscription → Service Bus queue trigger",
                ],
                hdr_fill = "0f766e", fill = "f0fdfa", border = "0d9488",
            ),
        ],
    ),
    dict(
        title    = "Phase 2 — Zone 2: Federated Adapters",
        subtitle = "Per-source Python Parser Models generated by Phase 1 · hosted on Databricks / AKS / Functions",
        accent   = "0369a1",
        sections = [
            dict(
                heading  = "Event Hubs Adapter  (fastavro · Apicurio Schema Registry · offset commit)",
                body     = [
                    "Receives Avro binary → deserialises with schema v2.1",
                    "Validates required fields: id, items, ts, status",
                    "Commits Kafka offset after successful parse",
                    "→ normalised dict passed to Zone 3 envelope builder",
                ],
                hdr_fill = "0369a1", fill = "f0fdfa", border = "0d9488",
            ),
            dict(
                heading  = "Blob / API Adapter  (pandas · pydantic · jmespath · Azure Doc Intelligence)",
                body     = [
                    "CSV:  reads file → pydantic model validates column types → null-fill strategy applied",
                    "API:  jmespath 'items[*].{sku:sku,qty:qty}' flattens nested JSON response",
                    "OCR:  Azure Doc Intelligence extracts {vendor, amount, date} from scanned PDF",
                ],
                hdr_fill = "0369a1", fill = "f0fdfa", border = "0d9488",
            ),
            dict(
                heading  = "CDC Adapter  (Debezium · azure-servicebus · op-type mapping)",
                body     = [
                    'Service Bus message: {"op":"u","before":{...},"after":{"status":"ACTIVE"}}',
                    "Maps op ∈ {c,u,d}  →  {INSERT, UPSERT, SOFT_DELETE}",
                    "Extracts transaction_id for idempotency check",
                ],
                hdr_fill = "0369a1", fill = "f0fdfa", border = "0d9488",
            ),
            dict(
                heading  = "DLQ (per adapter) — Service Bus dead-letter · Azure Monitor alert on backlog > 0",
                body     = [
                    "Any message failing schema validation  →  sent to DLQ immediately",
                    'Error envelope: {"source":"event_hubs","raw":...,"error":"field ts missing","retry":0}',
                    "Operator retries from DLQ after upstream fix  →  replay capability",
                ],
                hdr_fill = "991b1b", fill = "fef2f2", border = "ef4444",
                body_color = "7f1d1d",
            ),
        ],
    ),
    dict(
        title    = "Phase 2 — Zone 3: Canonical Envelope",
        subtitle = "Every adapter emits this identical structure · the transform engine ONLY sees this — never the raw format",
        accent   = "1e3a8a",
        sections = [
            dict(
                heading  = "Canonical Envelope Schema  (enforced via Azure Schema Registry v2.1)",
                body     = [
                    "{",
                    '  "pipeline_id":    "orders_v1",',
                    '  "source_type":    "event_hubs",      // or: blob / rest / cdc / audio / ocr',
                    '  "schema_version": "2.1",',
                    '  "ingestion_ts":   "2024-01-15T10:30:00Z",',
                    '  "payload":        { "order_id":"A123", "items":[...], "ts":1705312200000 },',
                    '  "confidence":     1.0,',
                    '  "errors":         []',
                    "}",
                ],
                hdr_fill = "1e3a8a", fill = "eff6ff", border = "3b82f6",
                body_color = "1e3a8a",
            ),
            dict(
                heading  = "Why the Canonical Envelope matters — format isolation",
                body     = [
                    "A CSV row, an API JSON response, a Kafka Avro event, a CDC change record,",
                    "an OCR-extracted invoice, and a speech transcript  ALL become this same structure.",
                    "",
                    "The generated PySpark code only references  payload.items  /  payload.ts  —",
                    "not whether the source was Kafka or a CSV file.",
                    "",
                    "→ Format changes require only a new adapter (Zone 2), NOT a new transform.",
                ],
                hdr_fill = "1e3a8a", fill = "eff6ff", border = "3b82f6",
                body_color = "1e3a8a", mono = False,
            ),
        ],
    ),
    dict(
        title    = "Phase 2 — Zone 4: Transformation Engine",
        subtitle = "Runs PySpark / SQL code Phase 1 wrote · three engine paths · no AI · no manifest",
        accent   = "6d28d9",
        sections = [
            dict(
                heading  = "Path A — Streaming  (Azure Databricks Structured Streaming + ADLS checkpoint)",
                body     = [
                    "Trigger:  new canonical envelope arrives on internal Kafka topic",
                    "Engine:   Databricks Structured Streaming + stateful Pandas UDFs",
                    "Code:     df.withColumn('items', explode(col('payload.items')))",
                    "          df.withColumn('ts', to_utc_timestamp(from_unixtime(col('payload.ts')/1000),'UTC'))",
                    "State:    checkpointed to ADLS Gen 2",
                ],
                hdr_fill = "6d28d9", fill = "faf5ff", border = "c4b5fd",
            ),
            dict(
                heading  = "Path B — Batch  (ADF schedule → Databricks job / Synapse Spark pool)",
                body     = [
                    "Trigger:  Azure Data Factory schedule (e.g. daily at 02:00 UTC)",
                    "Engine:   ephemeral Synapse Spark pool  OR  Databricks job cluster",
                    "Code:     df.groupBy('region').agg(F.round(F.sum('revenue'), 2).alias('revenue'))",
                    "          write_mode = WRITE_TRUNCATE  or  APPEND",
                ],
                hdr_fill = "6d28d9", fill = "faf5ff", border = "c4b5fd",
            ),
            dict(
                heading  = "Path C — SQL-Only  (Synapse Serverless Pool — no cluster needed)",
                body     = [
                    "Trigger:  Synapse scheduled SQL query",
                    "Engine:   Azure Synapse serverless SQL pool",
                    "Code:     generated T-SQL  INSERT INTO orders_clean SELECT ...",
                    "          Simple joins, aggregations — no PySpark cluster overhead",
                ],
                hdr_fill = "6d28d9", fill = "faf5ff", border = "c4b5fd",
            ),
        ],
    ),
    dict(
        title    = "Phase 2 — Zones 5, 6, 7: Validation · Sinks · Observability",
        subtitle = "Automated quality gates · five output destinations · full lineage captured via Purview",
        accent   = "0f766e",
        sections = [
            dict(
                heading  = "Zone 5 — Output Validation  (automated post-run checks)",
                body     = [
                    "① Row-count check:    output count ≈ source count  ±5% tolerance  (pandas / Synapse query)",
                    "② Schema compliance:  every column matches target_schema definition  (jsonschema · Great Expectations)",
                    "③ DLQ alert check:    backlog > 0  → Azure Monitor alert fires immediately",
                ],
                hdr_fill = "0f766e", fill = "f0fdfa", border = "0d9488", mono = False,
            ),
            dict(
                heading  = "Zone 6 — Output Sinks  (configured in manifest · wired by Phase 1 generated code)",
                body     = [
                    "• Azure Synapse Analytics  — partitioned analytics table          (pyodbc · SQLAlchemy)",
                    "• Azure Blob ADLS Gen 2    — Parquet / CSV with prefix structure   (azure-storage-blob)",
                    "• Azure SQL DB             — upsert with primary key merge         (SQLAlchemy · pyodbc)",
                    "• Azure SFTP endpoint      — ADLS SFTP for legacy partner ingestion",
                    "• Azure Event Hubs topic   — publish results back for downstream services (confluent-kafka-py)",
                ],
                hdr_fill = "047857", fill = "ecfdf5", border = "a7f3d0", mono = False,
            ),
            dict(
                heading  = "Zone 7 — Observability + Lineage",
                body     = [
                    "Completion event:  pipeline_complete published to Service Bus after every run",
                    "Purview lineage:   source → adapter → transform → sink  recorded automatically",
                    "Azure Monitor:     alerts on  job failure · lag spike · DLQ backlog · SLA breach",
                ],
                hdr_fill = "1e3a5f", fill = "eff6ff", border = "2563eb", mono = False,
            ),
        ],
    ),
]

P2_WALKTHROUGHS = [
    dict(
        title    = "Phase 2 Walkthrough — Streaming Order (Kafka Event Hubs → Synapse)",
        subtitle = "Event arrives · adapter normalises · transform explodes + converts · 2 rows written",
        accent   = "0f766e",
        steps = [
            ("Z1 — Event Hubs",
             '{"id":"A123","items":[{"sku":"X1","qty":2},{"sku":"X2","qty":1}],"ts":1705312200000,"status":"ACTIVE"}',
             "0f172a"),
            ("Z2 — EH Adapter",
             "Avro decoded → pydantic validates → offset committed",
             "0369a1"),
            ("Z3 — Envelope",
             '{"pipeline_id":"orders_v1","source_type":"event_hubs","payload":{...},"confidence":1.0,"errors":[]}',
             "1e3a8a"),
            ("Z4 — Explode",
             'df.withColumn("items", F.explode(col("payload.items")))\n→ 2 rows emitted from 1 Kafka message',
             "6d28d9"),
            ("Z4 — Timestamp",
             'df.withColumn("ts", to_utc_timestamp(from_unixtime(col("payload.ts")/1000),"UTC"))\n→ "2024-01-15T10:30:00Z"',
             "6d28d9"),
            ("Z5 — Validation",
             "Row count: 2  ✓   Schema: all fields present  ✓   DLQ: empty  ✓",
             "0f766e"),
            ("Z6 — Synapse rows",
             'Row 1: {id:"A123", sku:"X1", qty:2, ts:"2024-01-15T10:30:00Z", status:"ACTIVE"}\nRow 2: {id:"A123", sku:"X2", qty:1, ts:"2024-01-15T10:30:00Z", status:"ACTIVE"}',
             "047857"),
            ("Z7 — Purview",
             "event_hubs/orders → transform:orders_v1 → synapse/orders_clean  (lineage recorded)",
             "1e3a5f"),
        ],
    ),
    dict(
        title    = "Phase 2 Walkthrough — Batch CSV File (Blob → Synapse Sales Aggregation)",
        subtitle = "CSV file drops in Blob · adapter reads · aggregated → partitioned table written",
        accent   = "0f766e",
        steps = [
            ("Z1 — Blob Storage",
             "File: sales_2024-01-15.csv\nid,region,revenue,date\n1,South,142500.00,2024-01-15",
             "0f172a"),
            ("Z2 — Blob Adapter",
             "pandas reads CSV → pydantic validates column types → null-fill strategy applied",
             "0369a1"),
            ("Z3 — Envelope",
             '{"pipeline_id":"sales_v1","source_type":"blob","payload":{"region":"South","revenue":142500.0,"date":"2024-01-15"}}',
             "1e3a8a"),
            ("Z4 — GroupBy",
             'df.groupBy("region").agg(F.round(F.sum("revenue"), 2).alias("revenue"))',
             "6d28d9"),
            ("Z4 — Write",
             "WRITE_TRUNCATE → partitioned by date → Synapse Spark pool",
             "6d28d9"),
            ("Z5 — Validation",
             "Row count within ±5%  ✓   Schema 100% compliant  ✓   DLQ empty  ✓",
             "0f766e"),
            ("Z6 — Synapse row",
             '{region:"South", revenue:142500.0, date:"2024-01-15"}',
             "047857"),
            ("Z7 — Monitor",
             "ADF pipeline run logged · Purview: blob/sales → synapse/sales_clean · 0 alerts",
             "1e3a5f"),
        ],
    ),
    dict(
        title    = "Phase 2 Walkthrough — OCR Invoice (Blob PDF → Azure SQL)",
        subtitle = "Scanned invoice arrives · Doc Intelligence extracts fields · validated · upserted",
        accent   = "0f766e",
        steps = [
            ("Z1 — Blob (PDF)",
             "File: invoice_tata_20240115.pdf  (scanned, 1 page)",
             "0f172a"),
            ("Z2 — Doc Intelligence",
             "Azure Doc Intelligence API:\n→ {vendor:'Tata Steel', amount:'142,500', date:'15-Jan-2024'}",
             "0369a1"),
            ("Z2 — Type cast",
             "amount → float(142500.0)\ndate   → datetime(2024-01-15)",
             "0369a1"),
            ("Z3 — Envelope",
             '{"pipeline_id":"invoices_v1","source_type":"blob","payload":{vendor,amount,date},"confidence":0.96}',
             "1e3a8a"),
            ("Z4 — Transform",
             "df['amount'] = df['amount'].astype(float)\ndf['date']   = pd.to_datetime(df['date'])",
             "6d28d9"),
            ("Z5 — Validation",
             "confidence ≥ 0.9  ✓   amount > 0  ✓   date not null  ✓",
             "0f766e"),
            ("Z6 — Azure SQL",
             "UPSERT on invoice_id:\n{vendor:'Tata Steel', amount:142500.0, date:'2024-01-15'}",
             "047857"),
            ("Z7 — Purview",
             "blob/invoices → transform:invoices_v1 → sql/invoices_clean  (confidence tracked)",
             "1e3a5f"),
        ],
    ),
    dict(
        title    = "Phase 2 Walkthrough — Voice Call Recording (Blob MP4 → Synapse Analytics)",
        subtitle = "Audio file drops · transcribed · sentiment scored · flagged records written",
        accent   = "0f766e",
        steps = [
            ("Z1 — Blob (audio)",
             "File: call_centre_20240115_001.mp4  (3 min 42 sec)",
             "0f172a"),
            ("Z2 — Speech SDK",
             "Azure Speech-to-Text:\n→ transcript: 'My order A123 never arrived. This is unacceptable.'\n   confidence: 0.97",
             "0369a1"),
            ("Z3 — Envelope",
             '{"pipeline_id":"calls_v1","source_type":"blob","payload":{"transcript":"...","duration":222},"confidence":0.97}',
             "1e3a8a"),
            ("Z4 — Sentiment",
             "df['sentiment'] = df['transcript'].apply(azure_text_analytics_sentiment)\n→ score: -0.82",
             "6d28d9"),
            ("Z4 — Flag",
             "df['flagged'] = df['sentiment'] < -0.4\n→ True  (score -0.82 < threshold -0.40)",
             "6d28d9"),
            ("Z5 — Validation",
             "confidence ≥ 0.9  ✓   sentiment ∈ [-1,1]  ✓   flagged field not null  ✓",
             "0f766e"),
            ("Z6 — Synapse row",
             '{call_id:"001", sentiment:-0.82, flagged:true, date:"2024-01-15", duration:222}',
             "047857"),
            ("Z7 — Monitor",
             "Purview: blob/calls → synapse/call_analytics · 14 of 200 calls flagged today",
             "1e3a5f"),
        ],
    ),
]


# ─────────────────────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────────────────────

def main():
    prs = Presentation(SRC)
    original_count = len(prs.slides)   # 16

    # ── Build Phase 1 new slides at end ──────────────────────────────────────
    p1_start = len(prs.slides)
    make_overview_slide(prs, **P1_OVERVIEW)
    for spec in P1_ZONES:
        make_zone_slide(prs, **spec)
    for spec in P1_WALKTHROUGHS:
        make_walkthrough_slide(prs, **spec)
    p1_count = len(prs.slides) - p1_start

    # ── Build Phase 2 new slides at end ──────────────────────────────────────
    p2_start = len(prs.slides)
    make_overview_slide(prs, **P2_OVERVIEW)
    for spec in P2_ZONES:
        make_zone_slide(prs, **spec)
    for spec in P2_WALKTHROUGHS:
        make_walkthrough_slide(prs, **spec)
    p2_count = len(prs.slides) - p2_start

    # ── Reorder ───────────────────────────────────────────────────────────────
    # Target layout:
    #  [0-3 = orig slides 1-4]
    #  [4 .. 4+p1_count-1 = P1 new slides]
    #  [4+p1_count = orig slide 5]
    #  [4+p1_count+1 .. 4+p1_count+3 = orig slides 6-8]
    #  [4+p1_count+4 .. 4+p1_count+4+p2_count-1 = P2 new slides]
    #  [then orig slides 9-16]
    #
    # P1 new slides are currently at indices [original_count .. original_count+p1_count-1]
    # P2 new slides are currently at indices [original_count+p1_count .. original_count+p1_count+p2_count-1]

    # Move P1 block to position 4 (after slide index 3)
    for i in range(p1_count):
        # The next P1 slide to move is now at original_count + i (it hasn't moved yet)
        current = original_count + i
        target  = 4 + i
        _move_slide(prs, current, target)
        # After this move, the tail slides remain in same relative order

    # Now P1 block occupies indices 4 .. 4+p1_count-1
    # Orig slides 5-16 are now at 4+p1_count .. 4+p1_count+11
    # P2 block is at original_count+p1_count .. original_count+p1_count+p2_count-1
    #   but moving P1 shifted them: they are still at end, unchanged

    # Move P2 block to just AFTER orig slide 8
    # Orig slide 8 is at index: 4+p1_count + (8-5) = 4+p1_count+3
    p2_after = 4 + p1_count + 3   # index of orig slide 8
    p2_target_start = p2_after + 1

    p2_current_start = original_count + p1_count
    for i in range(p2_count):
        current = p2_current_start + i
        target  = p2_target_start + i
        _move_slide(prs, current, target)

    prs.save(DST)
    total = len(prs.slides)
    print(f"[OK] Saved: {DST}")
    print(f"   Original slides: {original_count}")
    print(f"   Phase 1 new slides added: {p1_count}   (1 overview + {len(P1_ZONES)} zones + {len(P1_WALKTHROUGHS)} walkthroughs)")
    print(f"   Phase 2 new slides added: {p2_count}   (1 overview + {len(P2_ZONES)} zones + {len(P2_WALKTHROUGHS)} walkthroughs)")
    print(f"   Total slides in output: {total}")

if __name__ == "__main__":
    main()

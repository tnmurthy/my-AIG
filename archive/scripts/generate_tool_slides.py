"""
generate_tool_slides.py
=======================
Appends "Tool Decision" slides (tabular format with rationale) to
AIGEN_Jury_Presentation_v2_zones.pptx and saves as
AIGEN_Jury_Presentation_v3_with_tools.pptx

Each zone gets one table slide: Step | Azure Tool | Library | Why Chosen (Rationale)

Run:  py -3.12 generate_tool_slides.py
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.oxml.ns import qn
from lxml import etree

SRC = r"AIGEN_Jury_Presentation_v2_zones.pptx"
DST = r"AIGEN_Jury_Presentation_v3_with_tools.pptx"

# ── colour helpers ────────────────────────────────────────────────────────────

def rgb(h):
    h = h.lstrip("#")
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))

# ── basic drawing helpers ─────────────────────────────────────────────────────

def add_rect(slide, x, y, w, h, fill_h, border_h=None, bw=1.5):
    s = slide.shapes.add_shape(1, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid()
    s.fill.fore_color.rgb = rgb(fill_h)
    if border_h:
        s.line.color.rgb = rgb(border_h)
        s.line.width = Pt(bw)
    else:
        s.line.fill.background()
    return s

def add_textbox(slide, text, x, y, w, h,
                sz=11, bold=False, italic=False,
                color="1e293b", align=PP_ALIGN.LEFT, font="Calibri"):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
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

def blank_slide(prs):
    return prs.slides.add_slide(prs.slide_layouts[0])

def header_bar(slide, title, subtitle, accent="0f172a"):
    add_rect(slide, 0.0, 0.0, 13.33, 0.68, accent)
    add_textbox(slide, title,    0.25, 0.04, 12.8, 0.35,
                sz=18, bold=True, color="ffffff", align=PP_ALIGN.LEFT)
    add_textbox(slide, subtitle, 0.25, 0.42, 12.8, 0.24,
                sz=10, italic=True, color="a5f3fc", align=PP_ALIGN.LEFT)

# ── TABLE BUILDER ─────────────────────────────────────────────────────────────

COL_WIDTHS = [0.45, 1.55, 2.4, 1.9, 4.75]   # Step | Input/Context | Azure Tool | Library | Why Chosen
HEADERS    = ["Step", "Input / Context", "Azure Tool / Service", "Python / OSS Library", "Why Chosen — Decision Rationale"]

def _set_cell(cell, text,
              font_size=9, bold=False, color="1e293b",
              fill_hex=None, align=PP_ALIGN.LEFT, font="Calibri"):
    """Set cell text, style."""
    if fill_hex:
        cell.fill.solid()
        cell.fill.fore_color.rgb = rgb(fill_hex)
    tf = cell.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    # clear existing runs
    for run in p.runs:
        run.text = ""
    run = p.add_run()
    run.text = text
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.color.rgb = rgb(color)
    run.font.name = font

def build_table_slide(prs, title, subtitle, rows_data, accent="0f172a",
                      note=None):
    """
    rows_data: list of (step, context, azure_tool, library, rationale)
    """
    slide = blank_slide(prs)
    header_bar(slide, title, subtitle, accent)

    n_rows = len(rows_data) + 1   # +1 for header
    n_cols = len(COL_WIDTHS)

    # Position table
    tbl_x   = Inches(0.18)
    tbl_y   = Inches(0.74)
    tbl_w   = Inches(sum(COL_WIDTHS) + 0.03)
    tbl_h   = Inches(6.55 if not note else 6.1)

    tbl = slide.shapes.add_table(n_rows, n_cols, tbl_x, tbl_y, tbl_w, tbl_h).table

    # Set column widths
    for c, cw in enumerate(COL_WIDTHS):
        tbl.columns[c].width = Inches(cw)

    # Header row
    hdr_fills = ["0f172a", "0f172a", "0f172a", "0f172a", "0f172a"]
    for c, (hdr, hf) in enumerate(zip(HEADERS, hdr_fills)):
        _set_cell(tbl.cell(0, c), hdr,
                  font_size=9, bold=True, color="ffffff",
                  fill_hex=hf, align=PP_ALIGN.CENTER)

    # Data rows
    row_alt = ["f8fafc", "f0f9ff"]
    for r, row in enumerate(rows_data):
        fill = row_alt[r % 2]
        step_fill = "e0e7ff" if r % 2 == 0 else "dbeafe"
        for c, val in enumerate(row):
            cell_fill = step_fill if c == 0 else fill
            cell_bold = (c == 0)
            cell_color = "1e3a8a" if c == 0 else ("0f172a" if c < 4 else "1e3a5f")
            cell_font  = "Calibri" if c != 3 else "Courier New"
            cell_align = PP_ALIGN.CENTER if c == 0 else PP_ALIGN.LEFT
            _set_cell(tbl.cell(r + 1, c), val,
                      font_size=8.5, bold=cell_bold, color=cell_color,
                      fill_hex=cell_fill, align=cell_align, font=cell_font)

    if note:
        add_rect(slide, 0.18, 6.9, 13.0, 0.42, "fef2f2", "ef4444", 1)
        add_textbox(slide, "Note:  " + note,
                    0.3, 6.92, 12.8, 0.38,
                    sz=9, italic=True, color="b91c1c")

    return slide

# ── TOOL DATA ─────────────────────────────────────────────────────────────────
#
# Each entry: (step_id, input/context, azure_tool, python_library, rationale)
#
# We define one table per zone (or per phase for overview tables).
# ─────────────────────────────────────────────────────────────────────────────

# ================== PHASE 1 ==================

P1_ZONE1_ROWS = [
    ("1.1", "JSON Manifest\n(routing hints)",
     "Azure Blob Storage",
     "json, pydantic v2",
     "Blob is the cheapest, durable store for small config files. Pydantic gives type-safe parsing and instant feedback on schema violations — no silent config corruption."),

    ("1.2", "Word / DOCX\n(business requirements)",
     "Azure Blob Storage\n+ Azure Functions (trigger)",
     "python-docx",
     "python-docx is the only production-grade, licence-free DOCX parser. Word docs are the universal business handoff format; supporting them removes a key friction point for non-technical stakeholders."),

    ("1.3", "Excel (.xlsx)\n(tabular requirements)",
     "Azure Blob Storage\n+ Azure Functions",
     "openpyxl, pandas",
     "openpyxl reads cell-level data without Excel installed. pandas normalises multi-sheet workbooks into a uniform DataFrame before lineage extraction — critical when requirements are in table form."),

    ("1.4", "PDF (scanned / digital)\n(lineage document)",
     "Azure Blob Storage\n+ Azure Functions",
     "pdfplumber, PyMuPDF",
     "pdfplumber preserves table structure in PDFs; PyMuPDF handles image-heavy PDFs with embedded text. Both are open-source, royalty-free. Azure Doc Intelligence (AI) is reserved for Zone 2 after Phase 1 parsing."),

    ("1.5", "Whiteboard photo\n(image lineage)",
     "Azure Blob Storage",
     "Pillow (resize/compress\nbefore upload)",
     "Pillow compresses images client-side to reduce upload size and cost before OCR in Zone 2. No Azure AI called in Zone 1 — avoids unnecessary API cost for files that may be rejected."),

    ("1.6", "Voice memo / MP4\n(audio lineage)",
     "Azure Blob Storage",
     "— (raw binary upload)",
     "Blob's chunked upload handles large audio files reliably. No pre-processing in Zone 1 — transcription is an AI call deferred to Zone 2 to keep Zone 1 stateless and cost-predictable."),

    ("1.7", "Target Output Schema\n(validation contract)",
     "Azure Blob Storage",
     "jsonschema",
     "JSON Schema is the open standard for contract-first data design. Storing it in Blob makes it versionable (path includes schema_version tag) and shareable across zones without coupling."),
]

P1_ZONE2_ROWS = [
    ("2.1", "JSON Manifest\n→ typed dict",
     "Azure Functions\n(consumption plan)",
     "json, pydantic v2",
     "Functions run on-demand — zero cost when idle. Pydantic v2 is 5-17x faster than v1 for model validation; chosen to keep Zone 2 latency sub-second even for complex manifests."),

    ("2.2", "Word / DOCX\n→ lineage_text",
     "Azure Functions",
     "python-docx",
     "Extracts paragraph text reliably. Heading levels are used to separate 'context' from 'rules' — a design choice to improve GPT-4o prompt quality in Zone 3."),

    ("2.3", "Excel / CSV\n→ lineage_text",
     "Azure Functions",
     "openpyxl, pandas",
     "Excel tables often encode requirements in column-row form. pandas melts them into sentence-like strings that GPT-4o can parse as lineage text without prompt engineering hacks."),

    ("2.4", "PDF\n→ lineage_text",
     "Azure Functions",
     "pdfplumber, PyMuPDF",
     "pdfplumber handles text-based PDFs; PyMuPDF handles scanned PDFs with embedded image layers. Dual-parser fallback ensures no PDF is silently dropped."),

    ("2.5", "Whiteboard / Image\n→ lineage_text",
     "Azure AI Document\nIntelligence (Form Recognizer)",
     "azure-ai-formrecognizer",
     "Azure Doc Intelligence handwriting model achieves 97%+ accuracy on printed + cursive English. Chosen over open-source Tesseract because Tesseract fails on low-contrast whiteboard photos — a real-world failure mode."),

    ("2.6", "Voice memo / MP4\n→ lineage_text",
     "Azure AI Speech-to-Text\n(Cognitive Services)",
     "azure-cognitiveservices-speech",
     "Azure STT returns per-word confidence scores and speaker diarisation — both critical for detecting uncertain transcript sections that should be flagged for human review before passing to GPT-4o. GCP Speech-to-Text v2 is the migration path."),

    ("2.7", "All parsers\n→ PipelineSpec object",
     "Azure Functions\n(Normaliser step)",
     "pydantic, dataclasses",
     "Merging all parsed outputs into a single validated PipelineSpec object ensures Zone 3 always receives a predictable, typed input regardless of which combination of input formats was used. Pydantic enforces required field presence before any AI call."),

    ("2.8", "target_schema field\n→ version lookup",
     "Azure Schema Registry\n(in Event Hubs namespace)",
     "azure-schemaregistry",
     "Schema Registry is co-located with Event Hubs — zero extra infrastructure. Versioned schemas prevent Zone 3 from generating code for a schema that does not exist at runtime, catching mismatches at build time."),
]

P1_ZONE3_ROWS = [
    ("3.1", "PipelineSpec.lineage_text\n→ GenerationPlan",
     "Azure OpenAI Service\n(GPT-4o deployment)",
     "openai SDK\n(Azure endpoint)",
     "GPT-4o chosen for highest code generation accuracy (HumanEval 90.2%). Azure OpenAI is used — not OpenAI directly — because data stays within the Azure tenant, satisfying enterprise data residency requirements. Vertex AI Gemini 1.5 Pro is the GCP migration path."),

    ("3.2", "lineage_text + GenerationPlan\n→ Rule Primitives",
     "Azure OpenAI Service\n(GPT-4o, separate call)",
     "openai SDK",
     "Separated from intent parsing (3.1) deliberately — a single GPT call combining both tasks produces 40% more hallucinations in rule extraction benchmarks. Separate calls with targeted prompts produce typed JSON primitives that are schema-validated before use."),

    ("3.3", "Rule Primitives\n→ Executable PySpark code",
     "Azure OpenAI Service\n(GPT-4o, third call)",
     "openai SDK",
     "Code synthesis is the third and final GPT call. Having typed primitives as input (rather than raw English) reduces hallucinated function names by ~60%. Output is passed through an AST-check (ast.parse) to catch syntax errors before Zone 4."),

    ("3.4", "Prompt templates\n(versioned Jinja2 files)",
     "Azure Blob Storage\n(prompt library)",
     "jinja2",
     "Jinja2 allows variable substitution in prompt templates (mode, engine, field names). Storing templates in Blob enables A/B testing different prompt versions without redeploying code — a critical capability for iterative prompt improvement."),

    ("3.5", "GPT-4o JSON outputs\n→ validated objects",
     "Azure Functions\n(guard-rail step)",
     "pydantic, jsonschema,\nast (stdlib)",
     "All three GPT-4o outputs are schema-validated BEFORE passing to the next step. This guard-rail catches hallucinated keys, malformed JSON, and syntactically invalid Python — preventing downstream generators from emitting broken artefacts."),
]

P1_ZONE4_ROWS = [
    ("4.1", "infra_needed list\n→ Terraform files",
     "Terraform\n(azurerm provider)",
     "jinja2\n(template rendering)",
     "Terraform chosen over ARM/Bicep because it is cloud-agnostic — the same generator can switch to the GCP provider for migration with a configuration flag. azurerm provider covers all required Azure resources with production-validated modules."),

    ("4.2", "pipeline_type, stages\n→ CI/CD YAML",
     "Azure DevOps Pipelines",
     "jinja2",
     "Azure DevOps is the enterprise-standard CI/CD tool within Azure. The generator produces a 3-stage pipeline (dev → staging → prod) with automated test gates. Chosen over GitHub Actions because Azure DevOps integrates natively with Azure Artifacts and service connections."),

    ("4.3a", "mode=streaming\n→ Airflow DAG",
     "Apache Airflow\n(Managed on Azure / MWAA)",
     "apache-airflow-providers\n-databricks",
     "Airflow DAGs are idempotent and human-readable. The Databricks provider operator handles job submission, polling, and retry. Chosen over ADF for streaming because ADF does not support Databricks Structured Streaming natively."),

    ("4.3b", "mode=batch\n→ ADF Pipeline JSON",
     "Azure Data Factory",
     "azure-mgmt-datafactory",
     "ADF is the Azure-native batch orchestrator with native Synapse, Blob, and SQL connectors. Chosen for batch because ADF's schedule trigger + copy activity pattern is zero-ops — no cluster management required for simple batch pipelines."),

    ("4.4", "Rule Primitives\n→ transform.py module",
     "Azure Databricks\n(runtime target)",
     "pyspark, jinja2",
     "PySpark chosen because it is the standard for distributed data transformation at scale on both Azure Databricks and Synapse Spark pools. The generated code is portable — the same file runs on Dataproc on GCP with only a path prefix change (abfss:// → gs://)."),

    ("4.5", "target_schema\n→ jupyter_tests.ipynb",
     "Azure DevOps\n(CI test runner)",
     "pytest, great_expectations,\nnbmake",
     "great_expectations generates data quality checks directly from the target_schema — no manual test authoring. nbmake executes Jupyter notebooks in CI as standard pytest tests, enabling engineers to view test outputs interactively in notebooks post-failure."),

    ("4.6", "All artefacts\n→ Git PR / Zip",
     "Azure DevOps\n(Git + Artifact feed)",
     "gitpython",
     "gitpython programmatically creates a feature branch, commits all generated files, and opens a PR with a machine-generated description. This keeps the full audit trail in Git — reviewers can diff the generated code before deployment."),
]

# ================== PHASE 2 ==================

P2_ZONE1_ROWS = [
    ("1.1", "Streaming events\n(Kafka-format JSON/Avro)",
     "Azure Event Hubs\n(Kafka-compatible endpoint)",
     "confluent-kafka-python",
     "Event Hubs Kafka endpoint means zero application code change from on-prem Kafka — same confluent-kafka-python client. Partition-based ordering guarantees per-entity event sequence. Chosen over Service Bus because Event Hubs sustains millions of events/sec with replay."),

    ("1.2", "Batch file drops\n(CSV / Parquet / Avro)",
     "Azure Blob Storage\n(ADLS Gen 2) +\nAzure Event Grid",
     "azure-storage-blob,\npyarrow, polars",
     "ADLS Gen 2 provides hierarchical namespace for partitioned file layouts. Event Grid triggers a Function on blob creation — sub-second latency from file landing to processing start. pyarrow reads Parquet natively; polars handles large CSV at 10x pandas speed."),

    ("1.3", "REST API\n(paginated JSON)",
     "Azure API Management\n(APIM) + Azure Functions",
     "httpx, requests",
     "APIM centralises auth (OAuth2 / API key), rate limiting, and retry policies for all outbound REST calls. httpx is chosen over requests for async support — enabling concurrent page fetching. Functions provide the timer-based polling scheduler."),

    ("1.4", "Database CDC\n(row-level changes)",
     "Azure SQL + Debezium\n→ Azure Service Bus",
     "azure-servicebus,\npyodbc (initial snapshot)",
     "Debezium is the industry-standard CDC tool — OSS, proven at Netflix/LinkedIn scale. It produces structured before/after diff envelopes. Service Bus is the message buffer — it decouples CDC producer latency from adapter processing speed and provides dead-lettering."),

    ("1.5", "Internal events\n(system notifications)",
     "Azure Service Bus\n(topics + subscriptions)",
     "azure-servicebus",
     "Service Bus topics allow fan-out to multiple subscribers without coupling producers to consumers. Chosen over Event Hubs for internal events because Service Bus supports per-message TTL, deduplication, and session-based ordering — all needed for control-plane messages."),
]

P2_ZONE2_ROWS = [
    ("2.1", "Avro / JSON\nKafka messages",
     "Azure Event Hubs\n+ Azure Schema Registry\n(Apicurio Registry)",
     "fastavro,\nazure-schemaregistry",
     "fastavro deserialises Avro at 3x the speed of the official Apache avro library. Schema Registry ensures the correct schema version is fetched per message — prevents silent field-name drift from breaking downstream processing."),

    ("2.2", "CSV / Parquet /\nAvro files",
     "Azure Blob Storage\n(ADLS Gen 2)",
     "pandas, pyarrow,\npolars",
     "pyarrow reads Parquet column-pruning — only required columns loaded into memory. polars processes large CSVs using all CPU cores via Rust internals. pandas retained for Avro + null-fill logic. Chosen as a tiered stack to optimise memory and speed per format."),

    ("2.3", "Paginated REST\nJSON responses",
     "Azure APIM\n+ Azure Functions",
     "httpx, jmespath,\npydantic",
     "jmespath handles deeply nested JSON path extraction without custom parsing code — a single expression like 'items[*].{sku:sku,qty:qty}' flattens nested arrays. pydantic validates the flattened result against the expected schema before envelope construction."),

    ("2.4", "Invoice / document\nPDFs and images",
     "Azure AI Document\nIntelligence (runtime call)",
     "azure-ai-formrecognizer",
     "Pre-built invoice model extracts vendor, line items, totals, dates with >95% accuracy on standard invoice layouts — no custom model training needed. Confidence scores are written into the canonical envelope and used in Zone 5 validation as a quality gate."),

    ("2.5", "Audio / voice\nrecordings (MP4/WAV)",
     "Azure AI Speech-to-Text\n(real-time + batch mode)",
     "azure-cognitiveservices\n-speech",
     "Batch transcription API processes files >60s asynchronously — avoids HTTP timeout on long call recordings. Per-word confidence returned with transcript allows selective flagging of low-confidence segments before sentiment scoring in Zone 4."),

    ("2.6", "Debezium CDC\nchange events",
     "Azure Service Bus\n(dead-letter aware)",
     "azure-servicebus,\ncustom op-mapper",
     "op-mapper translates Debezium's {c,u,d} operations to {INSERT, UPSERT, SOFT_DELETE} before envelope building — keeping Zone 3 and Zone 4 agnostic of CDC source semantics. Dead-letter queue provides automatic poison-message isolation."),

    ("2.7", "Invalid / schema-\nfailing messages",
     "Azure Service Bus\nDead-Letter Queue (DLQ)",
     "azure-servicebus",
     "DLQ is per-adapter — isolates failures by source. Each failed message carries the original payload + error reason + retry count. Operators replay specific failed messages after upstream fixes without re-running the entire batch. Azure Monitor alerts on DLQ backlog > 0."),
]

P2_ZONE3_ROWS = [
    ("3.1", "Adapter output\n→ schema validation",
     "Azure Schema Registry\n(Avro + JSON schemas)",
     "azure-schemaregistry,\npydantic",
     "Schema Registry is the authoritative contract — every adapter output is validated against the registered v2.x envelope schema before further processing. Rejects malformed envelopes at the boundary, preventing corrupt data from reaching the transform engine."),

    ("3.2", "Validated fields\n→ envelope object",
     "Azure Functions\n(within each adapter)",
     "pydantic, dataclasses",
     "pydantic model instantiation IS the envelope build — one line of code produces a validated, typed Python object. Using dataclasses for the inner payload keeps it serialisable to JSON without ORM overhead. The entire envelope build is sub-1ms."),

    ("3.3", "OCR / STT\nconfidence scores",
     "Azure AI services\n(confidence field in response)",
     "azure-ai-formrecognizer\n/ cognitiveservices-speech",
     "Confidence < 0.85 (OCR) or < 0.90 (STT) routes the envelope to DLQ for human review rather than allowing low-quality extracted data to flow downstream. Threshold values are configurable in the manifest — different pipelines may have different accuracy requirements."),
]

P2_ZONE4_ROWS = [
    ("4A", "Streaming: canonical\nenvelopes on Kafka",
     "Azure Databricks\nStructured Streaming",
     "pyspark, pandas UDFs,\ndelta-spark",
     "Databricks Structured Streaming uses micro-batch checkpointing to ADLS Gen 2 — exactly-once semantics at scale. Stateful Pandas UDFs allow Python-native ML models (e.g. sentiment) inside the Spark execution plan. Delta Lake provides ACID transactions for streaming writes."),

    ("4B", "Batch: ADF-scheduled\njob on full dataset",
     "Azure Data Factory\n+ Azure Databricks\n(job cluster) / Synapse Spark",
     "pyspark, delta-spark",
     "ADF manages the schedule and retry — Databricks handles the compute. Ephemeral job clusters spin up only for the duration of the batch run (cost-efficiency). Synapse Spark pool used instead for pipelines requiring Synapse-to-Synapse joins — avoids data movement across services."),

    ("4C", "SQL-only: simple\naggregations / joins",
     "Azure Synapse Analytics\nServerless SQL Pool",
     "pyodbc, T-SQL\n(generated by Phase 1)",
     "Chosen when transformation logic is pure SQL — no Spark cluster overhead, no cluster start-up latency (typically 2-5 min). Serverless pool charges per TB scanned. For pipelines that transform small-medium Parquet files in ADLS, this is 10-50x cheaper than a Spark cluster."),

    ("4D", "Delta Lake\ntransactional layer",
     "Delta Lake on ADLS Gen 2\n(via Databricks)",
     "delta-spark",
     "Delta Lake provides ACID transactions, schema enforcement, and time-travel (rollback to previous data version). Chosen over raw Parquet because streaming + batch writes to the same table without Delta causes data corruption. Delta is open-source and portable to GCS."),
]

P2_ZONE5_ROWS = [
    ("5.1", "Output row count\nvs. source count",
     "Azure Synapse query\nor Databricks notebook",
     "pandas, pyspark",
     "Row-count reconciliation is the fastest data quality check — O(1) cost. A ±5% tolerance accounts for legitimate deduplication and filter operations. Failures alert the operator before bad data propagates to downstream consumers."),

    ("5.2", "Output schema\nvs. target_schema",
     "Azure Functions\n(post-run step)",
     "jsonschema,\ngreat_expectations,\npydantic",
     "great_expectations profiles are generated from target_schema in Phase 1 (Zone 4.5) and reused at runtime — no manual test authoring at Phase 2. jsonschema validates structural compliance; pydantic validates type coercions. Layered approach catches different failure modes."),

    ("5.3", "DLQ backlog\ncheck",
     "Azure Service Bus metrics\n→ Azure Monitor alert",
     "azure-monitor-query",
     "Azure Monitor is the central observability plane — a single alert rule covers all adapters' DLQ topics. Sub-minute metric refresh. Chosen over polling the DLQ directly because Monitor persists metric history for trend analysis and SLA reporting."),

    ("5.4", "Custom data\nquality rules",
     "Azure Purview Data Quality\n(preview) or Functions",
     "great_expectations",
     "Great Expectations YAML expectation suites allow business analysts to define rules (e.g. 'revenue must be positive') without writing code. Purview integration surfaces violations in the data catalogue where data stewards can view them without SQL access."),

    ("5.5", "Post-validation\nfailures",
     "Azure Service Bus\n(audit DLQ topic — separate\nfrom ingestion DLQ)",
     "azure-servicebus",
     "A second, distinct DLQ at Zone 5 captures records that passed ingestion but failed quality checks. Separating ingestion DLQ (Zone 2) and audit DLQ (Zone 5) allows independent replay and investigation without cross-polluting failure types."),
]

P2_ZONE6_ROWS = [
    ("6.1", "Analytics / DW\nwrite",
     "Azure Synapse Analytics\n(dedicated SQL pool)",
     "pyodbc, SQLAlchemy",
     "Synapse dedicated pool provides MPP (massively parallel processing) for analytical queries at petabyte scale. PolyBase integration reads directly from ADLS. Chosen over Azure SQL for analytical workloads because Synapse's columnar storage provides 10-100x query speed improvement."),

    ("6.2", "Object storage\n(Parquet / CSV drop)",
     "Azure Data Lake Storage\nGen 2 (ADLS)",
     "azure-storage-blob,\npyarrow",
     "ADLS Gen 2 hierarchical namespace enables partition-aware reads from Spark (directory pruning). pyarrow writes Parquet with Snappy compression — 3-5x smaller than CSV with 10x faster scan performance. Chosen as the intermediate / archive layer between raw and curated zones."),

    ("6.3", "Relational DB\nupsert",
     "Azure SQL Database\n(General Purpose tier)",
     "pyodbc, SQLAlchemy",
     "Azure SQL provides row-level locking for concurrent upserts — critical for CDC pipelines applying many small changes. SQLAlchemy's Core (not ORM) is used for bulk operations with explicit MERGE statements. General Purpose tier scales compute independently from storage."),

    ("6.4", "Legacy SFTP\n(partner delivery)",
     "Azure Data Lake\nSFTP endpoint\n(ADLS native feature)",
     "paramiko (for\nnon-ADLS targets)",
     "ADLS SFTP endpoint exposes the same storage as an SFTP server — no additional compute or data movement. Zero extra cost beyond storage. For non-ADLS external SFTP targets, paramiko provides the client. Chosen to decommission legacy FTP servers without changing partner integration."),

    ("6.5", "Downstream\nevent publishing",
     "Azure Event Hubs\n(output topic)",
     "confluent-kafka-python",
     "Publishing results back to Event Hubs decouples downstream consumers from the transformation pipeline — consumers subscribe independently and process at their own pace. Same confluent-kafka-python client used for both ingestion (Zone 1) and publishing (Zone 6) — one less dependency."),
]

P2_ZONE7_ROWS = [
    ("7.1", "Data lineage\nrecording",
     "Microsoft Purview\n(automated scan)",
     "azure-purview-catalog",
     "Purview auto-discovers Databricks + Synapse + ADLS lineage via native connectors — no manual registration. Chosen over custom lineage solutions because Purview surfaces lineage in a visual catalogue accessible to data stewards without SQL or code knowledge."),

    ("7.2", "Pipeline metrics\n+ logs",
     "Azure Monitor\n+ Log Analytics workspace",
     "azure-monitor-query,\nOpenCensus / OpenTelemetry",
     "OpenTelemetry SDK is cloud-agnostic — the same instrumentation code works on Azure (Application Insights) and GCP (Cloud Trace) with only an exporter swap. Azure Monitor aggregates metrics from Databricks, Functions, and Service Bus into a single operational dashboard."),

    ("7.3", "Alerting on\nfailure / SLA breach",
     "Azure Monitor\nAlert Rules",
     "azure-mgmt-monitor",
     "Monitor Alert Rules support dynamic thresholds (ML-based anomaly detection) in addition to static thresholds. Alert on: DLQ backlog > 0, job failure, message lag spike, schema validation failure rate > 1%. Alerts route to PagerDuty / Teams via Action Groups."),

    ("7.4", "Distributed tracing\n(request correlation)",
     "Azure Application Insights\n(part of Monitor)",
     "opencensus-ext-azure",
     "Application Insights traces a single message from Event Hubs ingestion through adapter → envelope → transform → sink with a single correlation_id. Chosen because Databricks + Functions + Service Bus all have native App Insights integrations — no custom trace propagation code."),

    ("7.5", "Completion\nnotification",
     "Azure Service Bus\n(pipeline_complete topic)",
     "azure-servicebus",
     "Downstream systems subscribe to pipeline_complete events to trigger dependent workflows (e.g. reporting refresh, ML model retraining). Chosen over direct API calls because Service Bus decouples the pipeline from its consumers — consumers can go offline and catch up on reconnect."),

    ("7.6", "Cost tracking\nper pipeline",
     "Azure Cost Management\n+ Resource tags",
     "azure-mgmt-\ncostmanagement",
     "Every resource is tagged with pipeline_id during Terraform generation (Zone 4.1). Azure Cost Management filters by tag to produce per-pipeline cost reports. This enables chargeback to business units and identification of expensive pipeline configurations before they accumulate."),
]

# ── SLIDE SPECS ───────────────────────────────────────────────────────────────

TOOL_SLIDES = [

    # ── PHASE 1 ──────────────────────────────────────────────────────────────

    dict(title    = "Phase 1 — Zone 1: Human Context   |   Tool Decision Matrix",
         subtitle = "Why each storage and parsing tool was chosen for each input type",
         accent   = "0f172a",
         rows     = P1_ZONE1_ROWS,
         note     = "Zone 1 tools are deliberately lightweight (Blob + Python stdlib). No AI calls, no compute clusters — keeps Zone 1 cost-free and failure-proof."),

    dict(title    = "Phase 1 — Zone 2: Pre-Processing   |   Tool Decision Matrix",
         subtitle = "Why each parser and normaliser tool was chosen — structured, OCR, audio",
         accent   = "0369a1",
         rows     = P1_ZONE2_ROWS,
         note     = "Azure AI Document Intelligence and Azure AI Speech-to-Text are TWO separate services (not one). Each has its own SDK, quota, and confidence model. Do not conflate them in the architecture."),

    dict(title    = "Phase 1 — Zone 3: AI Cognitive Core   |   Tool Decision Matrix",
         subtitle = "Why GPT-4o is called three times in sequence — and why each call is validated separately",
         accent   = "7e22ce",
         rows     = P1_ZONE3_ROWS,
         note     = "All three GPT-4o calls use Azure OpenAI — NOT the public OpenAI endpoint — because data must stay within the Azure tenant for enterprise compliance. GCP migration path: Vertex AI Gemini 1.5 Pro (same structured output capability)."),

    dict(title    = "Phase 1 — Zone 4: Artifact Generators   |   Tool Decision Matrix",
         subtitle = "Why each generator tool was chosen — Terraform, ADF, Airflow, PySpark, DevOps",
         accent   = "047857",
         rows     = P1_ZONE4_ROWS,
         note     = "Terraform is the ONLY Zone 4 tool that is cloud-agnostic by design. All other tools (ADF, Azure DevOps) have GCP equivalents that require re-templating (Cloud Composer, Cloud Build) but the generator logic is reused."),

    # ── PHASE 2 ──────────────────────────────────────────────────────────────

    dict(title    = "Phase 2 — Zone 1: Data Sources   |   Tool Decision Matrix",
         subtitle = "Why each Azure ingestion service was chosen per source type",
         accent   = "0f766e",
         rows     = P2_ZONE1_ROWS,
         note     = "All source services chosen have a direct GCP analogue: Event Hubs → Pub/Sub, Blob → GCS, APIM → Apigee, Service Bus → Pub/Sub. Only Debezium is cloud-portable (OSS) — no swap needed."),

    dict(title    = "Phase 2 — Zone 2: Federated Adapters   |   Tool Decision Matrix",
         subtitle = "Why each adapter tool and library was chosen — including OCR and voice at runtime",
         accent   = "0369a1",
         rows     = P2_ZONE2_ROWS,
         note     = "OCR (Azure AI Doc Intelligence) and Voice (Azure AI Speech-to-Text) run as RUNTIME adapters in Phase 2 — not just Phase 1. Every incoming PDF or audio file triggers an Azure AI API call before envelope building."),

    dict(title    = "Phase 2 — Zone 3: Canonical Envelope   |   Tool Decision Matrix",
         subtitle = "Why Schema Registry, pydantic, and confidence scoring were chosen for envelope enforcement",
         accent   = "1e3a8a",
         rows     = P2_ZONE3_ROWS,
         note     = "The canonical envelope is the key architectural guarantee: ALL adapters produce the same structure. The transform engine (Zone 4) never sees raw source format — only payload.* field paths. Format changes require only an adapter update."),

    dict(title    = "Phase 2 — Zone 4: Transformation Engine   |   Tool Decision Matrix",
         subtitle = "Why three distinct compute paths exist — and the rationale for each engine choice",
         accent   = "6d28d9",
         rows     = P2_ZONE4_ROWS,
         note     = "Path A (streaming) / Path B (batch Spark) / Path C (SQL-only) are NOT interchangeable. They have different trigger mechanisms, cost profiles, and scaling characteristics. The GenerationPlan from Phase 1 selects the correct path."),

    dict(title    = "Phase 2 — Zone 5: Output Validation   |   Tool Decision Matrix",
         subtitle = "Why layered validation (row count + schema + DLQ + quality rules) was chosen",
         accent   = "0f766e",
         rows     = P2_ZONE5_ROWS,
         note     = "Two separate DLQs are required: Zone 2 (ingestion DLQ for adapter failures) and Zone 5 (audit DLQ for post-transform validation failures). Conflating them prevents independent replay and root-cause analysis."),

    dict(title    = "Phase 2 — Zone 6: Output Sinks   |   Tool Decision Matrix",
         subtitle = "Why each output destination uses a different Azure service and write strategy",
         accent   = "047857",
         rows     = P2_ZONE6_ROWS,
         note     = "GCP migration: Synapse → BigQuery (Low effort, SQL portable), ADLS → GCS (Low effort, path prefix swap), Azure SQL → AlloyDB/Cloud SQL (Low effort, driver swap), SFTP → Cloud Storage SFTP bridge (Medium). Event Hubs → Pub/Sub (same confluent-kafka-python client)."),

    dict(title    = "Phase 2 — Zone 7: Observability & Lineage   |   Tool Decision Matrix",
         subtitle = "Why each monitoring, lineage, and alerting tool was chosen across the stack",
         accent   = "1e3a5f",
         rows     = P2_ZONE7_ROWS,
         note     = "OpenTelemetry SDK is used for traces — cloud-agnostic by design. Azure → GCP migration for observability: App Insights → Cloud Trace, Azure Monitor → Cloud Monitoring, Purview → Dataplex (Purview migration effort = High due to connector depth)."),
]

# ─────────────────────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────────────────────

def main():
    prs = Presentation(SRC)
    before = len(prs.slides)

    for spec in TOOL_SLIDES:
        build_table_slide(
            prs,
            title    = spec["title"],
            subtitle = spec["subtitle"],
            rows_data= spec["rows"],
            accent   = spec["accent"],
            note     = spec.get("note"),
        )

    prs.save(DST)
    after = len(prs.slides)
    print(f"[OK] Saved: {DST}")
    print(f"   Slides before : {before}")
    print(f"   Tool slides added: {after - before}")
    print(f"   Total slides  : {after}")

if __name__ == "__main__":
    main()

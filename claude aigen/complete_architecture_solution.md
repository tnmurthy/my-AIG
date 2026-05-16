# AIGen Portfolio-Scale Architecture: Multi-Pipeline Solution

**Problem**: Handle multiple projects in portfolio, each with different source/sink requirements (JMS, Kafka, GCS, BQ), using low-code framework to generate transformation code (SQL/PySpark/Python), infrastructure (Terraform), and deployment pipelines (YAML).

**Solution**: AIGen - AI-Powered Data Pipeline Compiler with Low-Code Framework

---

## System Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                          AIGEN PLATFORM                                      │
│                   (Handles Entire Portfolio)                                 │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                               │
│  ┌────────────────────┐    ┌────────────────────┐    ┌────────────────────┐│
│  │  BUSINESS UNIT 1   │    │  BUSINESS UNIT 2   │    │  BUSINESS UNIT 3   ││
│  │   (Logistics)      │    │    (Finance)       │    │     (Retail)       ││
│  ├────────────────────┤    ├────────────────────┤    ├────────────────────┤│
│  │ Pipeline 1: Kafka  │    │ Pipeline 1: JMS    │    │ Pipeline 1: Kafka  ││
│  │ Pipeline 2: JMS    │    │ Pipeline 2: GCS    │    │ Pipeline 2: GCS    ││
│  │ Pipeline 3: Event  │    │ Pipeline 3: BQ     │    │ Pipeline 3: BQ     ││
│  │ Pipeline 4: SQL    │    │ Pipeline 4: S3     │    │ Pipeline 4: S3     ││
│  │ Pipeline 5: ADLS   │    │ Pipeline 5: Kafka  │    │ Pipeline 5: Snow   ││
│  │                    │    │ ... (8 total)      │    │ Pipeline 6: ADLS   ││
│  └────────────────────┘    └────────────────────┘    └────────────────────┘│
│           ↓                         ↓                          ↓             │
│  ┌────────────────────────────────────────────────────────────────────────┐ │
│  │              UNIFIED PIPELINE ORCHESTRATOR                              │ │
│  │         (Manages concurrent pipeline generation requests)               │ │
│  └────────────────────────────────────────────────────────────────────────┘ │
│                                    ↓                                          │
│  ┌────────────────────────────────────────────────────────────────────────┐ │
│  │                    LOW-CODE FRAMEWORK LAYER                             │ │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌────────────┐ │ │
│  │  │ AI Brain     │  │ Planner Brain│  │Execution Brain│  │Learning    │ │ │
│  │  │ (GPT-4o)     │  │ (NetworkX)   │  │ (Templates)   │  │System      │ │ │
│  │  │ ZONE 2       │  │ ZONE 5       │  │ ZONE 6        │  │ZONE 9      │ │ │
│  │  └──────────────┘  └──────────────┘  └──────────────┘  └────────────┘ │ │
│  └────────────────────────────────────────────────────────────────────────┘ │
│                                    ↓                                          │
│  ┌────────────────────────────────────────────────────────────────────────┐ │
│  │              SHARED PATTERN LIBRARY (100+ Patterns)                     │ │
│  │  Logistics (15) | Finance (28) | Retail (22) | Generic (35)            │ │
│  │  Auto-grows from successful deployments, shared across all projects    │ │
│  └────────────────────────────────────────────────────────────────────────┘ │
│                                    ↓                                          │
│  ┌────────────────────────────────────────────────────────────────────────┐ │
│  │                   DEPLOYMENT & RUNTIME LAYER                            │ │
│  │  Azure Databricks | Azure Data Factory | Azure DevOps | Monitoring     │ │
│  └────────────────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## Component Breakdown: AI-Generated vs Human-Developed

### **HUMAN-DEVELOPED COMPONENTS (Built Once, Used Forever)**

#### 1. Low-Code Framework Core (Platform Engineering Team)

```
┌─────────────────────────────────────────────────────────────────┐
│               LOW-CODE FRAMEWORK (Human-Written)                │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│ 1. CIR Schema Definition (Pydantic)                             │
│    - TransformNode types (filter, join, map, aggregate...)      │
│    - SourceNode types (kafka, jms, gcs, bigquery...)            │
│    - SinkNode types (delta_lake, bigquery, gcs...)              │
│    - EdgeDefinition for DAG structure                           │
│    File: aigen/core/schemas/cir_schema.py                       │
│    Version: 2.1                                                  │
│    Maintained by: Platform Engineering                          │
│                                                                  │
│ 2. Validation Framework (5 Levels)                              │
│    Level 1: Syntax Validator (Pydantic model_validate)          │
│    Level 2: Semantic Validator (custom logic)                   │
│    Level 3: DAG Validator (NetworkX)                            │
│    Level 4: Policy Validator (OPA Rego)                         │
│    Level 5: Self-Consistency Checker (DeepDiff)                 │
│    Files: aigen/core/validators/*.py                            │
│    Maintained by: Platform Engineering + Data Governance        │
│                                                                  │
│ 3. Template Library (Code Generation Patterns)                  │
│    ├── Transformation Templates                                 │
│    │   ├── pyspark_streaming.jinja2 (450 lines)                 │
│    │   ├── pyspark_batch.jinja2 (380 lines)                     │
│    │   ├── sql_batch.jinja2 (220 lines)                         │
│    │   └── python_dataflow.jinja2 (340 lines)                   │
│    ├── Infrastructure Templates                                 │
│    │   ├── terraform_azure_databricks.jinja2 (280 lines)        │
│    │   ├── terraform_gcp_dataflow.jinja2 (265 lines)            │
│    │   ├── terraform_aws_glue.jinja2 (290 lines)                │
│    │   └── terraform_shared_services.jinja2 (180 lines)         │
│    ├── Orchestration Templates                                  │
│    │   ├── adf_pipeline.jinja2 (160 lines)                      │
│    │   ├── airflow_dag.jinja2 (190 lines)                       │
│    │   └── step_functions.jinja2 (210 lines)                    │
│    ├── CI/CD Templates                                          │
│    │   ├── azure_devops.jinja2 (240 lines)                      │
│    │   ├── github_actions.jinja2 (200 lines)                    │
│    │   └── gitlab_ci.jinja2 (195 lines)                         │
│    └── DQ & Envelope Templates                                  │
│        ├── great_expectations.jinja2 (120 lines)                │
│        ├── deequ.jinja2 (110 lines)                             │
│        └── pydantic_envelope.jinja2 (95 lines)                  │
│    Files: aigen/templates/*.jinja2                              │
│    Maintained by: Senior Data Engineers (10+ years exp)         │
│    Updated: When best practices evolve                          │
│                                                                  │
│ 4. Source/Sink Adapters                                         │
│    ├── KafkaAdapter (streaming ingestion)                       │
│    ├── JMSAdapter (queue/topic messaging)                       │
│    ├── EventHubAdapter (Azure messaging)                        │
│    ├── GCSAdapter (Google Cloud Storage)                        │
│    ├── ADLSAdapter (Azure Data Lake Storage)                    │
│    ├── S3Adapter (AWS storage)                                  │
│    ├── BigQueryAdapter (GCP data warehouse)                     │
│    ├── SnowflakeAdapter (multi-cloud warehouse)                 │
│    ├── AzureSQLAdapter (relational database)                    │
│    ├── CosmosDBAdapter (NoSQL database)                         │
│    └── DeltaLakeAdapter (lakehouse sink)                        │
│    Files: aigen/adapters/*.py                                   │
│    Maintained by: Platform Engineering                          │
│                                                                  │
│ 5. Template Selection Engine                                    │
│    - Deterministic routing based on CIR metadata                │
│    - If streaming + pyspark → pyspark_streaming.jinja2          │
│    - If batch + sql → sql_batch.jinja2                          │
│    - If cloud=azure → terraform_azure_databricks.jinja2         │
│    File: aigen/core/template_selector.py                        │
│    Maintained by: Platform Engineering                          │
│                                                                  │
│ 6. DAG Execution Planner                                        │
│    - NetworkX-based graph engine                                │
│    - Topological sort, cycle detection                          │
│    - Parallelization strategy                                   │
│    - Retry policy assignment                                    │
│    File: aigen/core/dag_planner.py                              │
│    Maintained by: Platform Engineering                          │
│                                                                  │
│ 7. Governance & Policy Framework                                │
│    - OPA Rego policy rules                                      │
│    - Domain-specific policies (finance, logistics, retail)      │
│    - Compliance rules (SOX, GDPR, HIPAA)                        │
│    Files: aigen/policies/*.rego                                 │
│    Maintained by: Data Governance Team                          │
│                                                                  │
│ 8. Pattern Abstraction Logic                                    │
│    - Learns from successful deployments                         │
│    - Replaces specific values with placeholders                 │
│    - Stores in Azure AI Search                                  │
│    File: aigen/core/pattern_learner.py                          │
│    Maintained by: ML Engineering                                │
│                                                                  │
│ 9. Multi-Pipeline Orchestrator                                  │
│    - Spring Boot REST API (/generatePipeline)                   │
│    - Handles concurrent requests                                │
│    - Queue management, priority scheduling                      │
│    - Circuit breakers, rate limiting                            │
│    File: aigen/api/pipeline_orchestrator.java                   │
│    Maintained by: Platform Engineering                          │
│                                                                  │
│ 10. Seed Pattern Library (Initial Bootstrap)                    │
│     - 20-30 hand-crafted patterns                               │
│     - Covering common use cases                                 │
│     - streaming_join_enrichment                                 │
│     - batch_aggregation_rollup                                  │
│     - fraud_detection_realtime                                  │
│     - inventory_reconciliation                                  │
│     Files: aigen/patterns/seed/*.json                           │
│     Created by: Domain Experts                                  │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘

TOTAL HUMAN DEVELOPMENT EFFORT:
- Platform Engineering: 18 months (initial build)
- Template Development: 6 months (senior engineers)
- Validator Development: 4 months
- Adapter Development: 8 months (ongoing)
- ONE-TIME INVESTMENT: Reused for all pipelines
```

---

### **AI-GENERATED COMPONENTS (Per Pipeline Request)**

```
┌─────────────────────────────────────────────────────────────────┐
│          AI-GENERATED (Per Pipeline, Every Request)             │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│ 1. CIR (Canonical Intermediate Representation)                  │
│    Generated by: Azure OpenAI GPT-4o                            │
│    Input: Lineage document + source metadata + target schema    │
│    Output: Structured JSON (CIR v2.1 compliant)                 │
│    Contains:                                                     │
│    - Pipeline ID, mode (streaming/batch)                        │
│    - Sources (type, config, schema)                             │
│    - Transformation nodes (filter, join, aggregate...)          │
│    - DAG edges (execution dependencies)                         │
│    - Sinks (type, config, schema)                               │
│    - Confidence score, RAG pattern matched                      │
│    Example size: 150-300 lines of JSON                          │
│    Generation time: 9 minutes                                   │
│    Cost: $0.04 per pipeline                                     │
│                                                                  │
│ 2. Embedding Vectors (for RAG)                                  │
│    Generated by: text-embedding-ada-002                         │
│    Input: Lineage document description                          │
│    Output: 1536-dimensional vector                              │
│    Used for: Pattern similarity search                          │
│    Cost: $0.0001 per embedding                                  │
│                                                                  │
│ 3. Self-Consistency Analysis                                    │
│    Generated by: Two independent GPT-4o runs                    │
│    Input: Same lineage document (twice)                         │
│    Output: Two CIRs + DeepDiff comparison report                │
│    Used for: Confidence scoring                                 │
│    Cost: $0.08 (two runs)                                       │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘

TOTAL AI GENERATION PER PIPELINE:
- GPT-4o calls: 2-3 times
- Embedding generation: 1 time
- Total cost: ~$0.12 per pipeline
- Total time: ~12 minutes
- Output: CIR JSON (200-300 lines)
```

---

### **SYSTEM-GENERATED COMPONENTS (Deterministic, No AI)**

```
┌─────────────────────────────────────────────────────────────────┐
│    SYSTEM-GENERATED (Template Rendering, Per Pipeline)          │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│ Generated by: Jinja2 Template Engine + HCL Renderer             │
│ Input: CIR (from AI) + Templates (human-written)                │
│ Output: Complete codebase for pipeline                          │
│ Method: Deterministic substitution (no AI involved)             │
│                                                                  │
│ 1. PySpark Transformation Code                                  │
│    Template: pyspark_streaming.jinja2                           │
│    Input: CIR nodes, edges, sources, sinks                      │
│    Output: 180-500 lines of production PySpark                  │
│    Contains:                                                     │
│    - Spark session initialization                               │
│    - Source connectors (Kafka, JMS, SQL, etc.)                  │
│    - Transformations (filter, join, aggregate, enrich)          │
│    - Sink writers (Delta Lake, BigQuery, etc.)                  │
│    - Error handling, retry logic                                │
│    - Logging, metrics collection                                │
│    Example: delivery_tracking_v1_streaming.py (180 lines)       │
│                                                                  │
│ 2. SQL Transformation Code (if batch + SQL)                     │
│    Template: sql_batch.jinja2                                   │
│    Output: 100-300 lines of SQL                                 │
│    Contains: CTEs, joins, aggregations, window functions        │
│                                                                  │
│ 3. Terraform Infrastructure Code                                │
│    Template: terraform_azure_databricks.jinja2                  │
│    Output: 95-250 lines of HCL                                  │
│    Contains:                                                     │
│    - Event Hub / Kafka namespace                                │
│    - Databricks cluster configuration                           │
│    - Delta Lake storage accounts                                │
│    - Networking (VNets, subnets, NSGs)                          │
│    - IAM roles and permissions                                  │
│    - Key Vault integration                                      │
│    Example: delivery_tracking_v1_infra.tf (95 lines)            │
│                                                                  │
│ 4. Orchestration Pipeline                                       │
│    Template: adf_pipeline.jinja2                                │
│    Output: 80-150 lines of ADF JSON                             │
│    Contains:                                                     │
│    - Pipeline activities                                        │
│    - Databricks job execution                                   │
│    - Dependency management                                      │
│    - Retry policies, alerts                                     │
│    Example: delivery_tracking_v1_adf.json (82 lines)            │
│                                                                  │
│ 5. CI/CD Pipeline                                               │
│    Template: azure_devops.jinja2                                │
│    Output: 120-200 lines of YAML                                │
│    Contains:                                                     │
│    - Build stage (unit tests)                                   │
│    - Terraform plan/apply                                       │
│    - Databricks job deployment                                  │
│    - Shadow deployment stage                                    │
│    - Production deployment with approval gate                   │
│    Example: delivery_tracking_v1_cicd.yml (145 lines)           │
│                                                                  │
│ 6. Data Quality Suite                                           │
│    Template: great_expectations.jinja2                          │
│    Output: 50-100 lines of JSON                                 │
│    Contains: Expectation suite based on CIR DQ rules            │
│    Example: delivery_tracking_v1_dq.json (68 lines)             │
│                                                                  │
│ 7. Runtime Envelope (Pydantic Model)                            │
│    Template: pydantic_envelope.jinja2                           │
│    Output: 60-120 lines of Python                               │
│    Contains:                                                     │
│    - Pydantic model class                                       │
│    - Field validators (range checks, type checks)               │
│    - Custom validation logic                                    │
│    Example: envelope_delivery_tracking_v1.py (78 lines)         │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘

TOTAL SYSTEM GENERATION PER PIPELINE:
- Templates rendered: 6-7
- Total lines of code: 485-1200 (depends on complexity)
- Generation time: 6 seconds
- Method: Deterministic (same CIR → same code, always)
- Cost: $0 (no AI, just template rendering)
```

---

## The Low-Code Framework: Layer Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    LOW-CODE FRAMEWORK LAYERS                                 │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                               │
│  ┌────────────────────────────────────────────────────────────────────────┐ │
│  │ LAYER 1: USER INPUT LAYER (Zero Code)                                  │ │
│  ├────────────────────────────────────────────────────────────────────────┤ │
│  │ Users provide:                                                          │ │
│  │ 1. Lineage Document (natural language + structure)                     │ │
│  │    "Track deliveries in real-time. Join GPS with addresses.            │ │
│  │     Calculate distance and ETA. Group by region."                      │ │
│  │                                                                          │ │
│  │ 2. Source Metadata (JSON)                                               │ │
│  │    {                                                                     │ │
│  │      "sources": [                                                        │ │
│  │        {"type": "kafka", "topic": "gps-events", "schema": {...}},       │ │
│  │        {"type": "sql", "table": "addresses", "schema": {...}}           │ │
│  │      ]                                                                   │ │
│  │    }                                                                     │ │
│  │                                                                          │ │
│  │ 3. Target Schema (JSON)                                                 │ │
│  │    {                                                                     │ │
│  │      "sink": {                                                           │ │
│  │        "type": "delta_lake",                                             │ │
│  │        "schema": {"delivery_id": "string", "eta": "double", ...}        │ │
│  │      }                                                                   │ │
│  │    }                                                                     │ │
│  │                                                                          │ │
│  │ NO CODE WRITTEN BY USER                                                 │ │
│  └────────────────────────────────────────────────────────────────────────┘ │
│                              ↓                                               │
│  ┌────────────────────────────────────────────────────────────────────────┐ │
│  │ LAYER 2: AI INTERPRETATION LAYER                                       │ │
│  ├────────────────────────────────────────────────────────────────────────┤ │
│  │ Component: Azure OpenAI GPT-4o (AI-Generated)                          │ │
│  │ Input: Lineage + Source Metadata + Target Schema                       │ │
│  │ Process:                                                                 │ │
│  │ 1. RAG Pattern Search (Azure AI Search)                                │ │
│  │    - Embed lineage description                                          │ │
│  │    - Find similar patterns (cosine similarity > 0.85)                   │ │
│  │    - Inject as few-shot examples                                        │ │
│  │                                                                          │ │
│  │ 2. CIR Generation (GPT-4o)                                              │ │
│  │    - Understand transformation intent                                   │ │
│  │    - Map to CIR node types                                              │ │
│  │    - Build execution graph                                              │ │
│  │    - Output: Structured JSON (CIR)                                      │ │
│  │                                                                          │ │
│  │ 3. Self-Consistency Check                                               │ │
│  │    - Run GPT-4o twice independently                                     │ │
│  │    - Compare with DeepDiff                                              │ │
│  │    - Calculate confidence score                                         │ │
│  │                                                                          │ │
│  │ Output: CIR (200-300 lines JSON) + Confidence (0-1)                     │ │
│  └────────────────────────────────────────────────────────────────────────┘ │
│                              ↓                                               │
│  ┌────────────────────────────────────────────────────────────────────────┐ │
│  │ LAYER 3: VALIDATION LAYER (Human-Written Validators)                   │ │
│  ├────────────────────────────────────────────────────────────────────────┤ │
│  │ Components: 5-Level Validation Framework                               │ │
│  │                                                                          │ │
│  │ Level 1: Syntax (Pydantic schema validation)                           │ │
│  │ Level 2: Semantics (field existence, type compatibility)               │ │
│  │ Level 3: DAG (NetworkX cycle detection, topological sort)              │ │
│  │ Level 4: Policies (OPA governance rules)                               │ │
│  │ Level 5: Self-Consistency (DeepDiff comparison)                        │ │
│  │                                                                          │ │
│  │ Decision:                                                                │ │
│  │ - All 5 pass + confidence ≥ 0.85 → Proceed to Layer 4                  │ │
│  │ - Any fail OR confidence < 0.85 → Human review gate                    │ │
│  └────────────────────────────────────────────────────────────────────────┘ │
│                              ↓                                               │
│  ┌────────────────────────────────────────────────────────────────────────┐ │
│  │ LAYER 4: PLANNING LAYER (Human-Written DAG Engine)                     │ │
│  ├────────────────────────────────────────────────────────────────────────┤ │
│  │ Component: DAG Execution Planner (NetworkX)                            │ │
│  │                                                                          │ │
│  │ Process:                                                                 │ │
│  │ 1. Convert CIR to execution graph                                      │ │
│  │ 2. Identify parallelizable nodes                                       │ │
│  │ 3. Assign retry policies                                               │ │
│  │ 4. Calculate critical path                                             │ │
│  │                                                                          │ │
│  │ Output: Execution Plan with dependencies, parallelism, timing          │ │
│  └────────────────────────────────────────────────────────────────────────┘ │
│                              ↓                                               │
│  ┌────────────────────────────────────────────────────────────────────────┐ │
│  │ LAYER 5: CODE GENERATION LAYER (Human-Written Templates)               │ │
│  ├────────────────────────────────────────────────────────────────────────┤ │
│  │ Components: Template Library + Jinja2 Engine                           │ │
│  │                                                                          │ │
│  │ Process:                                                                 │ │
│  │ 1. Template Selection (deterministic routing)                          │ │
│  │    - If streaming + pyspark → pyspark_streaming.jinja2                 │ │
│  │    - If batch + sql → sql_batch.jinja2                                 │ │
│  │    - If azure → terraform_azure.jinja2                                 │ │
│  │                                                                          │ │
│  │ 2. Template Rendering (Jinja2 substitution)                            │ │
│  │    - Load template (human-written pattern)                             │ │
│  │    - Inject CIR values                                                  │ │
│  │    - Render complete code                                               │ │
│  │                                                                          │ │
│  │ Output:                                                                  │ │
│  │ - PySpark/SQL/Python code (transformation)                              │ │
│  │ - Terraform HCL (infrastructure)                                        │ │
│  │ - ADF JSON / Airflow Python (orchestration)                            │ │
│  │ - Azure DevOps YAML (CI/CD)                                            │ │
│  │ - Pydantic Python (runtime envelope)                                    │ │
│  │ - Great Expectations JSON (data quality)                               │ │
│  │                                                                          │ │
│  │ DETERMINISTIC: Same CIR + Same Template = Same Code                    │ │
│  └────────────────────────────────────────────────────────────────────────┘ │
│                              ↓                                               │
│  ┌────────────────────────────────────────────────────────────────────────┐ │
│  │ LAYER 6: TESTING & DEPLOYMENT LAYER (Human-Written Automation)         │ │
│  ├────────────────────────────────────────────────────────────────────────┤ │
│  │ Components: Test Harness + Deployment Pipeline                         │ │
│  │                                                                          │ │
│  │ Process:                                                                 │ │
│  │ 1. Unit Tests (Pydantic envelope validation)                           │ │
│  │ 2. Dry Run (1% sample data)                                            │ │
│  │ 3. Shadow Deployment (24hr comparison)                                 │ │
│  │ 4. Production Deployment (automated)                                    │ │
│  │ 5. Monitoring Setup (alerts, dashboards)                               │ │
│  │                                                                          │ │
│  │ Output: Pipeline running in production                                  │ │
│  └────────────────────────────────────────────────────────────────────────┘ │
│                              ↓                                               │
│  ┌────────────────────────────────────────────────────────────────────────┐ │
│  │ LAYER 7: LEARNING LAYER (Human-Written Logic, Auto-Executes)           │ │
│  ├────────────────────────────────────────────────────────────────────────┤ │
│  │ Component: Pattern Abstraction Engine                                  │ │
│  │                                                                          │ │
│  │ Process (after successful deployment):                                  │ │
│  │ 1. Collect runtime metrics (throughput, latency, cost)                 │ │
│  │ 2. Abstract CIR to pattern (replace specifics with placeholders)       │ │
│  │ 3. Store in pattern library (Azure AI Search)                          │ │
│  │ 4. Update confidence scores for similar patterns                       │ │
│  │                                                                          │ │
│  │ Output: Pattern Library grows (improves future pipelines)              │ │
│  └────────────────────────────────────────────────────────────────────────┘ │
│                                                                               │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## Multi-Pipeline Orchestration Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                   MULTI-PIPELINE ORCHESTRATOR                                │
│                      (Spring Boot REST API)                                  │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                               │
│  ┌────────────────────────────────────────────────────────────────────────┐ │
│  │ API Endpoints                                                           │ │
│  ├────────────────────────────────────────────────────────────────────────┤ │
│  │ POST /api/v1/pipeline/generate                                         │ │
│  │   - Single pipeline generation                                          │ │
│  │   - Input: { lineageDoc, sourceMetadata, targetSchema }                │ │
│  │   - Output: { pipelineId, cirId, status, artifacts }                   │ │
│  │                                                                          │ │
│  │ POST /api/v1/pipeline/generate/batch                                   │ │
│  │   - Multi-pipeline generation (up to 50 concurrent)                    │ │
│  │   - Input: [ {pipeline1}, {pipeline2}, ... ]                           │ │
│  │   - Output: [ {pipeline1Status}, {pipeline2Status}, ... ]              │ │
│  │                                                                          │ │
│  │ GET /api/v1/pipeline/{pipelineId}/status                               │ │
│  │   - Check generation progress                                           │ │
│  │                                                                          │ │
│  │ GET /api/v1/pipeline/{pipelineId}/artifacts                            │ │
│  │   - Download generated code                                             │ │
│  │                                                                          │ │
│  │ GET /api/v1/patterns/search?query={query}                              │ │
│  │   - Search pattern library                                              │ │
│  └────────────────────────────────────────────────────────────────────────┘ │
│                                    ↓                                          │
│  ┌────────────────────────────────────────────────────────────────────────┐ │
│  │ Request Queue & Priority Management                                    │ │
│  ├────────────────────────────────────────────────────────────────────────┤ │
│  │ Azure Service Bus (queue-based processing)                             │ │
│  │                                                                          │ │
│  │ Priority Levels:                                                         │ │
│  │ 1. CRITICAL (production hotfix) → Process immediately                  │ │
│  │ 2. HIGH (production new pipeline) → Process within 5 min               │ │
│  │ 3. MEDIUM (staging pipeline) → Process within 30 min                   │ │
│  │ 4. LOW (dev/test pipeline) → Process when capacity available           │ │
│  │                                                                          │ │
│  │ Concurrency: 10 parallel pipeline generations                          │ │
│  │ Rate Limit: 100 requests/hour per business unit                        │ │
│  │ Circuit Breaker: If >5 failures in 10 min, pause queue                 │ │
│  └────────────────────────────────────────────────────────────────────────┘ │
│                                    ↓                                          │
│  ┌────────────────────────────────────────────────────────────────────────┐ │
│  │ Worker Pool (Generation Engines)                                       │ │
│  ├────────────────────────────────────────────────────────────────────────┤ │
│  │                                                                          │ │
│  │ ┌───────────┐  ┌───────────┐  ┌───────────┐  ┌───────────┐            │ │
│  │ │ Worker 1  │  │ Worker 2  │  │ Worker 3  │  │ Worker N  │            │ │
│  │ │ Pipeline  │  │ Pipeline  │  │ Pipeline  │  │ Pipeline  │            │ │
│  │ │ Gen       │  │ Gen       │  │ Gen       │  │ Gen       │            │ │
│  │ │ Engine    │  │ Engine    │  │ Engine    │  │ Engine    │            │ │
│  │ └───────────┘  └───────────┘  └───────────┘  └───────────┘            │ │
│  │                                                                          │ │
│  │ Each worker:                                                             │ │
│  │ - Picks pipeline from queue                                             │ │
│  │ - Runs through 9 zones (1→2→3→4→5→6→7→8→9)                            │ │
│  │ - Publishes status updates to Event Hub                                │ │
│  │ - Stores artifacts in Azure Blob Storage                               │ │
│  │ - Updates pattern library on success                                    │ │
│  │                                                                          │ │
│  │ Auto-scaling: 5 workers (low load) → 20 workers (high load)            │ │
│  └────────────────────────────────────────────────────────────────────────┘ │
│                                    ↓                                          │
│  ┌────────────────────────────────────────────────────────────────────────┐ │
│  │ Shared Services                                                         │ │
│  ├────────────────────────────────────────────────────────────────────────┤ │
│  │ • Azure OpenAI (GPT-4o) - Shared across all workers                    │ │
│  │ • Azure AI Search (RAG patterns) - Shared read, isolated write          │ │
│  │ • Azure Redis (semantic cache) - Shared cache pool                     │ │
│  │ • Azure Cosmos DB (metadata store) - Pipeline registry                 │ │
│  │ • Azure Blob Storage (artifact store) - Organized by project/pipeline  │ │
│  │ • Azure Monitor (observability) - Centralized logging/metrics           │ │
│  └────────────────────────────────────────────────────────────────────────┘ │
│                                                                               │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## Portfolio View: Multi-Project Example

```
┌─────────────────────────────────────────────────────────────────────────────┐
│              AIGEN PLATFORM - PORTFOLIO DASHBOARD (Month 6)                  │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                               │
│  Business Unit: LOGISTICS (SwiftShip)                                        │
│  ├─ Pipeline 1: delivery_tracking_v1                                         │
│  │  Source: Kafka (GPS) + Azure SQL (Addresses)                             │
│  │  Sink: Delta Lake                                                         │
│  │  Status: ✅ LIVE (99.87% uptime)                                          │
│  │  Generated: 180 lines PySpark, 95 lines Terraform                         │
│  │  Cost: $1,281/month                                                       │
│  │                                                                            │
│  ├─ Pipeline 2: route_optimization_v1                                        │
│  │  Source: Kafka (Traffic) + Azure SQL (Routes)                            │
│  │  Sink: Delta Lake                                                         │
│  │  Status: ✅ LIVE (99.91% uptime)                                          │
│  │  Generated: 210 lines PySpark, 98 lines Terraform                         │
│  │  Cost: $1,456/month                                                       │
│  │                                                                            │
│  ├─ Pipeline 3: driver_performance_v1                                        │
│  │  Source: Kafka (Driver Events) + Parquet (Historical)                    │
│  │  Sink: BigQuery                                                           │
│  │  Status: ✅ LIVE (99.94% uptime)                                          │
│  │  Generated: 195 lines PySpark, 112 lines Terraform                        │
│  │  Cost: $892/month                                                         │
│  │                                                                            │
│  ├─ Pipeline 4: fuel_consumption_v1                                          │
│  │  Source: JMS Queue (Fuel Data) + Azure SQL (Vehicles)                    │
│  │  Sink: Delta Lake                                                         │
│  │  Status: ✅ LIVE (99.88% uptime)                                          │
│  │  Generated: 168 lines PySpark, 89 lines Terraform                         │
│  │  Cost: $734/month                                                         │
│  │                                                                            │
│  └─ Pipeline 5: maintenance_alerts_v1                                        │
│     Source: Event Hub (Sensor Data) + Cosmos DB (Maintenance Records)       │
│     Sink: Delta Lake + Kafka (Alerts)                                        │
│     Status: ✅ LIVE (99.92% uptime)                                          │
│     Generated: 223 lines PySpark, 127 lines Terraform                        │
│     Cost: $1,123/month                                                       │
│                                                                               │
│  Logistics Total: 5 pipelines, $5,486/month                                  │
│  Pattern Library Contribution: 15 logistics-specific patterns                │
│                                                                               │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                               │
│  Business Unit: FINANCE (FinCorp)                                            │
│  ├─ Pipeline 1: transaction_validation_v1                                    │
│  │  Source: JMS Queue (Transactions) + BigQuery (Account Rules)             │
│  │  Sink: BigQuery (Validated Transactions)                                 │
│  │  Status: ✅ LIVE (99.99% uptime - SOX compliance)                         │
│  │  Generated: 245 lines SQL, 134 lines Terraform                            │
│  │  Cost: $2,134/month                                                       │
│  │                                                                            │
│  ├─ Pipeline 2: fraud_detection_v1                                           │
│  │  Source: Kafka (Transaction Stream) + Azure SQL (Fraud Rules)            │
│  │  Sink: Delta Lake + Event Hub (Alerts)                                   │
│  │  Status: ✅ LIVE (99.98% uptime)                                          │
│  │  Generated: 312 lines PySpark, 156 lines Terraform                        │
│  │  Cost: $3,456/month                                                       │
│  │                                                                            │
│  ├─ Pipeline 3: reconciliation_v1                                            │
│  │  Source: GCS (Bank Statements) + BigQuery (Internal Ledger)              │
│  │  Sink: Azure Synapse (Reconciliation Reports)                            │
│  │  Status: ✅ LIVE (99.95% uptime)                                          │
│  │  Generated: 287 lines SQL, 145 lines Terraform                            │
│  │  Cost: $1,987/month                                                       │
│  │                                                                            │
│  └─ ... (5 more pipelines)                                                   │
│                                                                               │
│  Finance Total: 8 pipelines, $14,892/month                                   │
│  Pattern Library Contribution: 28 finance-specific patterns                  │
│                                                                               │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                               │
│  Business Unit: RETAIL (MegaMart)                                            │
│  ├─ Pipeline 1: inventory_sync_v1                                            │
│  │  Source: Kafka (Inventory Updates) + Snowflake (Product Master)          │
│  │  Sink: Delta Lake                                                         │
│  │  Status: ✅ LIVE (99.89% uptime)                                          │
│  │  Generated: 178 lines PySpark, 102 lines Terraform                        │
│  │  Cost: $1,234/month                                                       │
│  │                                                                            │
│  ├─ Pipeline 2: sales_aggregation_v1                                         │
│  │  Source: GCS (Daily Sales Files) + BigQuery (Store Hierarchy)            │
│  │  Sink: BigQuery (Sales Analytics)                                         │
│  │  Status: ✅ LIVE (99.93% uptime)                                          │
│  │  Generated: 198 lines SQL, 87 lines Terraform                             │
│  │  Cost: $876/month                                                         │
│  │                                                                            │
│  └─ ... (4 more pipelines)                                                   │
│                                                                               │
│  Retail Total: 6 pipelines, $7,234/month                                     │
│  Pattern Library Contribution: 22 retail-specific patterns                   │
│                                                                               │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                               │
│  PORTFOLIO SUMMARY                                                            │
│  ├─ Total Pipelines: 19                                                      │
│  ├─ Total Cost: $27,612/month (runtime)                                      │
│  ├─ Total Lines Generated: ~9,800 lines of code                              │
│  ├─ Total Build-Time AI Cost: ~$2.28 (19 × $0.12)                           │
│  ├─ Total Deployment Time: 38 hours (24hr shadow × 19, parallelized)         │
│  ├─ Total Active Engineering Time: ~4.75 hours (15 min × 19)                │
│  ├─ Pattern Library: 100 patterns (15 + 28 + 22 + 35 generic)               │
│  ├─ Average Confidence: 0.91 (high)                                          │
│  ├─ Average Generation Time: 12 minutes                                      │
│  └─ System Uptime: 99.91%                                                     │
│                                                                               │
│  If built manually: 19 × 37 hours = 703 hours (17.5 weeks)                   │
│  With AIGen: 19 × 15 min = 4.75 hours + 24hr automated testing               │
│  Time Savings: 698.25 hours (99.3% reduction)                                │
│                                                                               │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## Pattern Library Growth & Cross-Domain Learning

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    PATTERN LIBRARY EVOLUTION                                 │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                               │
│  MONTH 0 (Platform Launch)                                                   │
│  ├─ Seed Patterns: 20 (hand-crafted by domain experts)                      │
│  │  ├─ streaming_join_enrichment                                             │
│  │  ├─ batch_aggregation_rollup                                              │
│  │  ├─ cdc_merge_upsert                                                      │
│  │  ├─ slowly_changing_dimension                                             │
│  │  └─ ... (16 more generic patterns)                                        │
│  └─ Status: SEED (unproven in production)                                    │
│                                                                               │
│  MONTH 1 (Logistics Onboarding)                                              │
│  ├─ New Pipelines: 5 (SwiftShip)                                             │
│  ├─ Patterns Learned: 15 (logistics-specific)                                │
│  │  ├─ vehicle_tracking_with_eta (from delivery_tracking_v1)                │
│  │  │  Learned: Haversine distance, division-by-zero ETA protection         │
│  │  ├─ route_optimization_realtime (from route_optimization_v1)             │
│  │  │  Learned: Traffic data join, alternate route calculation              │
│  │  ├─ driver_performance_metrics (from driver_performance_v1)              │
│  │  │  Learned: Window functions for moving averages, percentile ranks      │
│  │  └─ ... (12 more logistics patterns)                                      │
│  ├─ Pattern Status: SEED → PROVEN_IN_PRODUCTION                              │
│  └─ Total Patterns: 35 (20 seed + 15 logistics)                              │
│                                                                               │
│  MONTH 2 (Finance Onboarding)                                                │
│  ├─ New Pipelines: 8 (FinCorp)                                               │
│  ├─ Patterns Learned: 28 (finance-specific)                                  │
│  │  ├─ transaction_validation_rules (from transaction_validation_v1)        │
│  │  │  Learned: Multi-level validation cascades, audit trail generation     │
│  │  ├─ fraud_detection_realtime (from fraud_detection_v1)                   │
│  │  │  Learned: Pattern matching on event sequences, threshold alerts       │
│  │  ├─ reconciliation_three_way (from reconciliation_v1)                    │
│  │  │  Learned: Multi-source matching, discrepancy identification           │
│  │  └─ ... (25 more finance patterns)                                        │
│  ├─ Cross-Domain Learning:                                                   │
│  │  └─ Finance borrows: Real-time streaming patterns from logistics          │
│  └─ Total Patterns: 63 (20 + 15 + 28)                                        │
│                                                                               │
│  MONTH 3 (Retail Onboarding)                                                 │
│  ├─ New Pipelines: 6 (MegaMart)                                              │
│  ├─ Patterns Learned: 22 (retail-specific)                                   │
│  │  ├─ inventory_real_time_sync (from inventory_sync_v1)                    │
│  │  │  Learned: Stock level aggregation, reorder point calculation          │
│  │  ├─ sales_multi_dimensional_rollup (from sales_aggregation_v1)          │
│  │  │  Learned: CUBE/ROLLUP operations, hierarchy traversal                 │
│  │  └─ ... (20 more retail patterns)                                         │
│  ├─ Cross-Domain Learning:                                                   │
│  │  ├─ Retail borrows: Streaming from logistics, validation from finance    │
│  │  └─ Logistics borrows: Customer segmentation from retail                 │
│  └─ Total Patterns: 85 (20 + 15 + 28 + 22)                                   │
│                                                                               │
│  MONTH 6 (Steady State)                                                      │
│  ├─ Total Pipelines: 19                                                      │
│  ├─ Total Patterns: 100 (20 seed + 15 logistics + 28 finance + 22 retail    │
│  │                         + 15 generic evolved patterns)                    │
│  ├─ Pattern Quality:                                                          │
│  │  ├─ PROVEN_IN_PRODUCTION: 80 (used 3+ times)                             │
│  │  ├─ VALIDATED: 15 (used 1-2 times)                                        │
│  │  └─ DEPRECATED: 5 (replaced by better patterns)                          │
│  │                                                                            │
│  ├─ Cross-Pollination Examples:                                              │
│  │  ├─ Division-by-zero protection (logistics → finance, retail)            │
│  │  ├─ Audit trail generation (finance → logistics, retail)                 │
│  │  ├─ Real-time aggregation (logistics → finance, retail)                  │
│  │  └─ Customer segmentation (retail → logistics for driver segmentation)   │
│  │                                                                            │
│  └─ Impact on New Pipelines:                                                 │
│      ├─ Average confidence: 0.91 (up from 0.78 at launch)                   │
│      ├─ Average generation time: 12 min (down from 25 min)                  │
│      └─ Semantic cache hit rate: 68% (similar pipelines)                    │
│                                                                               │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## Summary: Complete Architecture Breakdown

### **Human-Developed (One-Time Investment)**
| Component | Lines of Code | Team | Time Investment |
|-----------|---------------|------|-----------------|
| CIR Schema | 800 | Platform Eng | 2 months |
| 5-Level Validators | 2,400 | Platform Eng | 4 months |
| Template Library (12 templates) | 6,800 | Senior Data Eng | 6 months |
| Source/Sink Adapters (11 types) | 4,200 | Platform Eng | 8 months |
| DAG Planner | 1,200 | Platform Eng | 2 months |
| Template Selector | 600 | Platform Eng | 1 month |
| Pattern Abstraction Logic | 900 | ML Eng | 2 months |
| Multi-Pipeline Orchestrator | 2,100 | Platform Eng | 3 months |
| Governance Policies | 400 | Data Governance | 2 months |
| Seed Patterns (20) | 1,600 | Domain Experts | 3 months |
| **TOTAL** | **21,000 lines** | **Mixed** | **18 months** |

**ONE-TIME: Reused for unlimited pipelines**

### **AI-Generated (Per Pipeline)**
| Component | Generated By | Size | Cost | Time |
|-----------|--------------|------|------|------|
| CIR | GPT-4o | 200-300 lines JSON | $0.04 | 9 min |
| Embedding Vector | ada-002 | 1536 dimensions | $0.0001 | <1 sec |
| Self-Consistency CIR | GPT-4o (2nd run) | 200-300 lines JSON | $0.04 | 9 min |
| **TOTAL** | **AI** | **~500 lines** | **$0.08** | **~18 min** |

**PER PIPELINE: Generated fresh each time**

### **System-Generated (Per Pipeline, Deterministic)**
| Component | Generated By | Size | Cost | Time |
|-----------|--------------|------|------|------|
| PySpark Code | Jinja2 Template | 180-500 lines | $0 | 2 sec |
| Terraform Code | HCL Template | 95-250 lines | $0 | 1 sec |
| Orchestration | JSON Template | 80-150 lines | $0 | 1 sec |
| CI/CD YAML | YAML Template | 120-200 lines | $0 | 1 sec |
| DQ Suite | JSON Template | 50-100 lines | $0 | <1 sec |
| Pydantic Envelope | Python Template | 60-120 lines | $0 | <1 sec |
| **TOTAL** | **Templates** | **485-1,320 lines** | **$0** | **6 sec** |

**PER PIPELINE: Deterministic rendering**

---

## Key Architectural Principles

### **1. Separation of Concerns**
- **AI**: Understands intent, generates CIR (design-time only)
- **Templates**: Generate code (deterministic, no AI)
- **Validators**: Ensure quality (human-written rules)
- **Runtime**: Executes generated code (zero AI)

### **2. Low-Code Framework = Templates**
- Users write: 0 lines of code
- Users provide: Natural language + JSON structure
- Framework generates: 485-1,320 lines of production code
- Abstraction level: Business intent → Production deployment

### **3. Multi-Tenant Architecture**
- One platform → unlimited projects/pipelines
- Isolated execution (no cross-pipeline interference)
- Shared pattern library (cross-domain learning)
- Domain-specific governance (finance stricter than retail)

### **4. Continuous Learning**
- Every deployment teaches the system
- Pattern library grows automatically
- Cross-domain knowledge propagates
- System gets faster and smarter over time

### **5. Deterministic Code Generation**
- Same CIR + Same Template = Same Code (always)
- No AI variability in production artifacts
- Fully auditable (lineage → CIR → template → code)
- Version-controlled (templates in Git)

---

**This architecture solves the problem statement by providing a complete low-code framework that accepts JSON input (source, sink, transformation logic) and outputs production-ready code (SQL/PySpark/Python/Terraform/YAML) for multiple projects in a portfolio, with AI used only for understanding intent, not for writing code.**

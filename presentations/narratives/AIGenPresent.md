

## Slide 1: Title Of Problem Statement
Digi NexusTeam Name
Design and develop an AI-powered solution that automates the
creation of data transformation pipelines based on structured input
metadata and transformation logic using low code framework
## Problem Statement :
Number of Teammates :
## Mentors :
## Leadership :
## Date Of Submission :

Details of Original Problem Statement
## 
Content: Teams should present the original problem statement provided by the leadership.
## 
Name Leader who suggested the problem statement

Problem Statement —Why We Are Building AIGEN
Weeks per pipeline
Every new data feed requires a data
engineer to manually build ingestion,
transformation, infra and deployment
code. One pipeline = 2–4 weeks.
ATLAS congestion today
Shared queue architecture means one
failing source blocks all others. Error
handling gaps cause silent data loss. No
replay capability per source.
Specialist dependency
Only senior engineers can build
pipelines. Business analysts who
understand the transformation logic
cannot express it in code without help.
Result: inconsistent pipelines, high cost, slow time-to-value, and a system (ATLAS) that cannot scale to meet demand
Problem Statement —Why We Are Building AIGEN

## Team Introduction
Role of Each Team Member
## 
Content: Each team member should be listed, along with their specific roles and contributions to the project. This ensures
that responsibilities are clearly defined. Teams should include:
o
Name of the team member.
o
Specific tasks or areas they focused on (e.g., data analysis, algorithm design, report writing).

Details of Original Problem Statement
## The
## Problem
Every data team faces the same silent tax
—not a tools problem, not a skills
problem, but a
repetition problem.
60–70% of engineer time
goes to pipeline scaffolding
IDC Data Engineering Practices Study, 2023
## The Manual Pipeline Tax
Weeks per pipeline
Every new data flow requires: parse lineage
docs → map schemas → write PySpark →
provision infra → configure CI/CD. All by hand.
Every time.
Scarce specialist talent
Only senior data engineers can navigate the
full stack. Teams are bottlenecked on 2–3
people who hold institutional knowledge.
Inconsistency at scale
No two pipelines look the same. Standards
drift, governance gaps appear, and audits
become painful and expensive.
Cost of rework
Schema changes, engine migrations, and
compliance updates require re-doing
everything from scratch —compounding delay
and cost.

## Team Digi Nexus
What if writing a data pipeline
took minutes, not weeks?
AIGen —The AI-Powered Data Pipeline Compiler for the Enterprise
## 70%
of engineering time
spent on boilerplate
## 10×
faster pipeline
delivery with AIGen
## 100%
deterministic output
no AI hallucinations in code
Build-time AI intelligence · Runtime determinism · Enterprise governance · Azure-native

T h e   I n s i g h t
AI should plan.
Templates should build.
Every company has the same transformation patterns. Filter rows. Join datasets. Aggregate metrics.
Enrich from lookups. The problem is nobody has turned these patterns into a compiler —until now.
Old way
Manual craftsmanship
-  Read lineage doc (hours)
-  Infer transformation intent
-  Write PySpark from scratch
-  Hand-wire orchestration
-  Configure CI/CD manually
-  Repeat for every pipeline
AIGen
Trusted AI Compiler
-  Upload lineage → intent parsed by AI
-  RAG retrieves proven pattern
-  CIR produced: structured plan
-  Template renders PySpark, SQL, Terraform, ADF
-  5-level validation gates
-  One-click CI/CD to production

Think of AIGen as a compiler for data pipelines —AI is the front-end that understands intent, templates are the back-end that
produce code. The middle contract is the CIR.
AI Brain
Design-time only
Azure OpenAI GPT-4o
Reads lineage docs, maps schemas, retrieves
proven RAG patterns, produces structured CIR
—never writes executable code
## Planner Brain
Design-time only
Custom DAG Engine
Converts CIR into a Directed Acyclic Graph
defining execution order, parallelism, and
multi-engine routing
## Execution Brain
Build & deploy time
Jinja2 / HCL Templates
Deterministically renders PySpark, SQL,
Terraform, ADF, DevOps YAML —identical CIR
always produces identical code
## Critical Design Principle:
AI NEVER generates PySpark, SQL, Terraform or YAML directly. It produces only a structured plan (CIR). Deterministic templates render all
executable code —eliminating hallucination from production.
The Solution: AIGen — Trusted AI Pipeline Compiler

## 1
## Upload Inputs
Lineage JSON + source metadata + target schema
↳PII redacted before any LLM call
## 2
RAG + AI Plan
Pattern retrieved · GPT-4o interprets intent
↳Semantic cache: >95% match skips LLM
## 3
CIR Generated
Structured plan: nodes, edges, confidence
↳Engine-agnostic · version-controlled
## 4
5-Level Validation
Syntax · Semantic · DAG · Policy · Self-consistency
↳Human gate if confidence < 0.85
## 5
## Code Generated
PySpark · SQL · Terraform · ADF · DevOps YAML
↳100% deterministic templates, zero AI
## 6
## Deploy & Monitor
Unit tests · Dry run · Shadow deploy · CI/CD
↳Atlas lineage · Azure Monitor · audit log
How It Works:  From Lineage Document to Production Pipeline in 6 Steps

Six differentiators that no existing solution combines
Trusted AI Compiler model
AI plans, templates build. Hallucination is structurally eliminated —
not just mitigated.
CIR: the universal contract
One intermediate plan generates PySpark, SQL, Terraform, ADF,
Airflow, and Pydantic envelope models simultaneously.
RAG pattern intelligence
Reusable transformation patterns stored schema-agnostically. The
platform gets smarter after every deployed pipeline.
Self-healing feedback loop
DQ failures feed back to the next CIR generation cycle. The system
learns from runtime reality.
5-level validation + human gate
Syntax → SemanƟc → DAG → Policy → Self-consistency. Low-
confidence outputs require human approval before promotion.
Zero AI at runtime
Strict mode: GPT-4, Codex, Document Analyzer are all confined to
design-time. Production runs are 100% deterministic.
Why AIGen Is Different

## 10×
Faster pipeline delivery
Weeks → hours for standard flows
## 70%
Engineering cost reduction
Routine scaffolding eliminated
## $4.5B
DataOps market by 2027
## CAGR 23% · IDC 2024
## 100%
Audit trail on every artefact
Built-in governance, zero retrofit
Who benefits
## Data Engineering Teams
Focus on architecture and optimisation —not
boilerplate. Senior engineers become
multipliers, not bottlenecks.
## Enterprise Data Platforms
Enforce coding standards, security policies, and
governance rules at generation time —not in
post-deployment audits.
## Business & Product Leaders
Data products reach production faster. New
data sources go from idea to insight in days, not
quarters.
Competitive moat:
RAG pattern library compounds over time —every deployed pipeline makes the system smarter. GitHub Copilot writes code; AIGen compiles entire
governed data pipelines. No direct competitor combines AI planning + deterministic code gen + 5-level validation + runtime envelope contracts.
## Business Impact & Market Opportunity

What's built
Build-time: 8-zone AI compiler pipeline (fully designed & documented)
Runtime: 8-zone streaming engine with Zero-AI strict mode
CIR schema: engine-agnostic, versioned, JSON-validated
5-level validaƟon pipeline: syntax → semanƟc → DAG → policy → self-
consistency
Envelope contract: CIR generates runtime Pydantic models at build time
Observability: Apache Atlas lineage + Azure Monitor + feedback loop to
## CIR
RAG pattern library: abstract schema patterns, vector search, TTL
governance
Architecture phases
## Phase 1  — Foundation
Prompt engineering, JSON schema enforcement, template code gen,
manual RAG curation
## Phase 2  — Intelligence
RAG auto-learning, RAGAS evaluation, confidence-based model routing
GPT-4o-mini GPT-4o
## Phase 3  — Optimisation
Domain fine-tuning, semantic cache, batch pipeline API, auto-healing
with LLM diagnosis
Azure-native · fully managed · scales horizontally
Azure OpenAIAzure AI SearchDatabricksAzure Data FactoryTerraformAzure DevOpsApache AtlasDelta Lake
Technical Confidence  ·  Built, Validated, Production-Ready

We didn't build another AI tool.
We built the compiler that every data team has been waiting
for.
AIGen brings together AI intelligence, deterministic execution, enterprise governance, and a self-improving
pattern library into a single, production-grade platform. It doesn't replace data engineers —it turns every data
engineer into a 10×engineer.
Problem proven
60–70% of time on boilerplate.
Every data team. Every company.
Solution original
AI Compiler metaphor. CIR contract.
No hallucinations in production
code.
Built & validated
8-zone build-time + 8-zone
runtime. Architecture documented,
feedback-corrected.
Market ready
$4.5B DataOps market. Azure-
native. Scales from POC to
enterprise.
Team Digi Nexus  ·  AIGen  ·  Making pipelines boring again.

Scope of the Problem Statement for Digithon
## 
Content: In this slide, teams should explain the boundaries of the problem they are solving for Digithon Scope.
o
What is included and what is not.
o
Mention any focus areas or sub-problems they are prioritizing.
o
This slide helps define the extent of the solution, avoiding scope creep.

Timeline for Project Milestones
## 
Content: Teams should outline the key milestones they have completed or plan to complete. This can include:
o
Project start date.
o
Data collection phase.
o
Model development.
o
Testing and validation.
o
Final report preparation and submission.
o
Teams should use a timeline format to make this clear and visually appealing.

## Key Parameters Considered
## 
Content: Here, teams should outline the critical factors or metrics that influenced their approach.
o
Mention the key variables or parameters they used in building their solution.
o
Examples might include cost factors, efficiency, time, or any industry-specific KPIs.
o
Teams should briefly explain why these parameters were prioritized.
o
Mention Softwaresand infra used

## Assumptions Taken
## 
Content: Teams should list any assumptions they made during the problem-solving process. These could be related to:
o
Data availability.
o
Technological capabilities.
Constraints that might not have been explicitly mentioned in the original problem statement but are being considered in their
solution.

Approach/Logic Used to Solve the Problem
## Statement
## 
Content: Teams should describe their methodology or the logical steps they followed to develop the solution. They can
include:
o
A flowchart or diagram to visualize their approach.
o
Tools or technologies they used (e.g., specific algorithms, software).
A step-by-step explanation of the process they followed to achieve their solution.
*Can be multiple slides

Solution Overview —AIGEN in One Picture
What AIGEN Is
-  A single API endpoint that accepts a manifest or
lineage document and produces a complete deployable
pipeline bundle
-  Azure OpenAI GPT-4o extracts transformation rules
from business language —never hand-coded
-  Generates PySpark, SQL, Beam, Java for
transformations plus Terraform, Azure Pipelines YAML,
and Airflow DAGs
## •  Entirely Azure-native: Databricks, Synapse, Event Hubs,
ADF, DevOps, Blob Storage, Key Vault
Phase 1 —Build Time
Manifest / lineage doc → AI core → generators → deployable bundle
Runs once · developer-triggered · no real data involved
Deploy once
Phase 2 —Run Time
Real data arrives → adapter → canonical envelope → transformaƟon
→ sink
Runs always · data-triggered · no AI · no manifest read
Event Hubs · Blob · API · CDC → Databricks / Synapse → Synapse / SQL /
## SFTP
The two phases share exactly one thing: the deployed artifact files.  Phase 1 writes them.  Phase 2 executes them.  They never run
simultaneously.



Build-Time Low-Level Architecture
User input → AI interpretaƟon → CIR → DAG → Code generaƟon → ValidaƟon → Azure DevOps CI/CD
## User Inputs
AI Interpretation
## CIR
## Validation
DAG Planner
## Code Gen
Pre-Deploy QA
## CI/CD

USER INPUTS  ·  Lineage Documents · Source/Sink Metadata · Target Schema
Every pipeline generation starts here. Three input types are accepted and merged into a single normalised payload before any AI processing begins.
## Lineage Document
-  JSON or natural language format
-  Transformation intent & rules
-  Field mappings, join/filter logic
-  Business rule descriptions
## Source Metadata
-  Kafka topic / REST API config
-  JMS queue / DB connector spec
-  Schema registry references
-  Key Vault connection refs
## Target Schema
-  Destination field definitions
-  Types, nullable flags, PKs
-  Partitioning strategy
-  Parquet / SQL / JSON shape
Input Quality Gate  ·  schema completeness · PII redaction before LLM · prompt injection scan · confidence pre-score assigned
## EXAMPLE INPUT
## { "pipeline":"orders_v1",  "sources":["kafka:orders","sql:customers"],
"transforms":[{"op":"filter","expr":"amount > 100"},{"op":"join","on":"customer_id"},
{"op":"agg","groupBy":["region"],"metric":"sum(amount)"}],
## "sink":"adls:curated" }
Tools: presidio · regex · JSON schema validator · Azure Document Intelligence
USER INPUTS  ·  Lineage Documents · Source/Sink Metadata · Target Schema

The AI layer is the platform's semantic brain —confined to design-time only. It interprets intent and produces a structured plan (CIR). It never writes
executable code.
RAG Pattern Retrieval
-  Embed input → Azure AI Search
-  Top-K cosine similarity retrieval
-  Abstract pattern matched & injected
-  Confidence score elevated on match
-  Pattern: sum(<metric>) GROUP BY <entity>
Azure OpenAI Inference
-  GPT-4o for complex lineage
-  GPT-4o-mini for simple transforms
•FuncƟon calling → JSON schema output
-  Self-consistency: two runs compared
-  Mismatch → low-confidence flag
## Semantic Cache
-  Embed input → cosine similarity check
-  >95% match → return cached CIR
-  No LLM call if cache hit
-  Azure Cache for Redis (TTL 24h)
-  Cache HIT → skip to Zone 3 directly
## DESIGN-TIME FLOW
Input arrivesRAG pattern retrievedPrompt augmentedLLM generates CIRSelf-consistency checkCIR produced
PROMPT CONTRACT (function_calling)
system: "You are a transformation planner. Output ONLY
valid JSON."
model: "gpt-4o"  temperature: 0  response_format:
json_object
confidence threshold: 0.85  self_consistency_runs: 2
## KEY RULE
AI (GPT-4/5) is confined to Zone 2 ONLY.
It never generates PySpark, SQL, Terraform, or YAML.
The CIR is the boundary —all code comes from deterministic templates.
## AI INTERPRETATION LAYER
Design-time only · Azure OpenAI GPT-4/5 · Structured JSON output · No code generated

The CIR is the single most critical artifact. It decouples AI interpretation from code execution —identical CIR always producesidentical code, across any engine.
Engine-Agnostic
Same CIR → PySpark, SQL, Terraform, ADF,
## Airflow
## Deterministic
Identical input always produces identical
output
## Extensible
New node types added without breaking
existing CIRs
## Validatable
Full JSON schema + semantic validation
before use
FULL CIR EXAMPLE  (orders_v1 pipeline)
{ "pipelineId": "orders_v1",
## "mode": "streaming",
## "sources": [{"id":"kafka_orders","type":"kafka",
## "topic":"orders"}],
## "transformations": [
## {"type":"filter","condition":"amount > 100"},
{"type":"join","joinType":"inner","on":"customer_id"},
{"type":"aggregate","groupBy":["region"],
## "agg":{"total":"sum(amount)"}}],
## "sinks":[{"id":"adls_curated","type":"adls",
## "path":"/curated/orders"}],
## "nodes":["filter_orders","join_customers","agg_region"
## ],
## "edges":[["filter_orders","join_customers"],
## ["join_customers","agg_region"]],
## "parallelism":{"filter_orders":"independent",
## "agg_region":"depends_on:
join_customers"},
"metadata":{"confidence":0.92,"ragPattern":"agg_v2"},
## "validated":true, "version":"2.1" }
## SUPPORTED NODE TYPES
ExamplePurposeNode Type
amount > 100Row-level predicatefilter
inner / left on customer_idMulti-source mergejoin
sum(amount) GROUP BY regionGroup + metricsaggregate
source.field → target_fieldField projectionmap
## CANONICAL INTERMEDIATE REPRESENTATION (CIR)
·  AI output · Engine-agnostic contract · Validated before use

The enterprise trust anchor. Every CIR must pass all 5 validation levels in sequence. No pipeline is generated unless every gateclears.
## L1
## Syntax
-   JSON schema
enforcement
-   Required field presence
-   Type validation on all
fields
-   Enum constraints
checked
jsonschema · pydantic v2
## L2
## Semantic
-   Field existence across
schemas
-   Join type compatibility
-   Agg correctness check
-   Type alignment
enforcement
custom semantic validator
## L3
## DAG
-   Cycle detection in graph
-   Orphan node
identification
-   Missing input references
-   Parallel path verification
networkx · topological sort
## L4
## Policy
-   No SELECT * permitted
-   Scoped IAM roles only
-   No raw PII in outputs
-   Zone cross-join
restrictions
OPA (Open Policy Agent)
## L5
Self-Consistency
-   Two independent AI
CIRs generated
-   Diff comparison on
node types
-   Mismatch → low-
confidence flag
-   Score < 0.85 → human
gate
deepdiff · azure-openai (2nd pass)
All 5 levels pass  →  CIR promoted to Zone 5 DAG Planner  |  Any level fails  →  rejected, engineer noƟfied with diff report
CODE EXAMPLE  — L1 Syntax check (Pydantic v2)
class Transformation(BaseModel):
id: str;  type:
## Literal['filter','join','aggregate','map','flatten']
inputs: list[str];  config: dict  # validated
CODE EXAMPLE  — L3 DAG cycle check (networkx)
G = nx.DiGraph()
## G.add_edges_from(cir['edges'])
if not nx.is_directed_acyclic_graph(G): raise
CyclicDAGError()
## VALIDATION & GUARDRAILS
·  5-Level pipeline · CIR must pass all levels before code generation starts

The DAG Engine converts the validated CIR into an execution graph. Without this layer, AI output becomes unmanageable spaghetti —the DAG is the
structural backbone of every pipeline.
## Dependency Resolution
Determines exactly what runs first and what depends
on what
## Parallel Execution
Independent DAG nodes run concurrently —
performance gain
Multi-Engine Support
Same DAG → PySpark job OR SQL pipeline OR
Streaming job
## Orchestration Mapping
DAG nodes map directly to ADF activities / Airflow
tasks
## Observability
Retry only failed nodes · trace lineage · monitor
bottlenecks
DAG EXECUTION GRAPH  — orders_v1 example
kafka:orders
kafka:customers
filter
amount>100
join
customer_id
aggregate
by region
## ADLS
curated
Step 1 (parallel): ingest orders + customers
Step 2 → filter → join → aggregate → sink (serial)
## Human Review Gate
-  Triggered if confidence < 0.85
-  DAG visualisation rendered for engineer
-  Explainability report attached
-  Manual CIR override possible
•APPROVED → conƟnue  |  REJECTED → back to Zone 2
Tools: networkx · custom DAGEngine class · Azure DevOps approval gate · email notification
## TRANSFORMATION PLANNER
· DAG ENGINE  ·  CIR → ExecuƟon graph · Dependency resoluƟon · Parallelism

Deterministic Jinja2 / HCL templates render all runnable artifacts from the DAG. AI is not involved here. Identical CIR always produces identical output —
this is the reliability guarantee.
PySpark Job
Databricks batch + streaming
filter · join · agg · explode
Delta Lake write · checkpoints
df.filter(col('amount')>100
## )
## .join(cust_df,
## 'customer_id')
.groupBy('region').agg({'am
ount':'sum'})
Jinja2 · pyspark template
SQL Pipeline
## Azure Synapse Analytics
T-SQL transformations
CTAS · external tables · ADLS
SELECT region, SUM(amount)
AS total
FROM orders o JOIN
customers c
ON o.customer_id = c.id
WHERE o.amount > 100
GROUP BY region
Jinja2 · sql template
## Terraform Scripts
Azure infra-as-code
Event Hub · ADLS · Databricks
least-privilege IAM roles
resource "azurerm_eventhub"
## "orders" {
name                =
## "orders"
resource_group_name =
var.rg
capacity            = 1
## }
Terraform · HCL template
ADF Pipeline JSON
Orchestration control plane
Scheduling · dependencies
Retry policies · alerts
{"type":"ForEach","activiti
es":[
{"type":"DatabricksNotebook
## ",
## "retry":3,"timeout":"01:00:
## 00",
"linkedServiceName":"adb_ls
## "}]}
Jinja2 · ADF ARM template
DevOps YAML —azure-pipelines.yml (generated)
stages: [{ stage: build, jobs:[{script:'pip install -r requirements.txt && pytest tests/'}]},
{ stage: deploy_staging, dependsOn: build,
jobs:[{task:'TerraformApply@0',env:'staging'},{task:'AzureDataFactory@0'}]},
{ stage: deploy_production, dependsOn: deploy_staging, condition: succeeded() }]
## CODE GENERATION ENGINE
·  Template engine only · DeterminisƟc · No AI inference · DAG node → ArƟfact

Four mandatory quality gates run sequentially before any pipeline touches production. Failure at any gate stops promotion andnotifies the engineering
team.
## G1 · Unit Tests
-  Auto-generated from CIR plan
-  Field mapping assertions
-  Null handling edge cases
-  Schema output shape verified
def test_filter():
assert
df.filter('amount>100').coun
t() > 0
def test_join_key():
assert 'customer_id' in
result.columns
pytest · pyspark-testing
G2 · Dry Run (1% sample)
-  Execute on sampled dataset
-  Verify output shape + types
-  Row counts within ±5%
-  Runs on ephemeral cluster
spark.conf.set('sample.fract
ion','0.01')
df_sample =
df.sample(fraction=0.01)
result =
pipeline.run(df_sample)
assert abs(result.count()-
expected)*100/expected < 5
Databricks ephemeral cluster
## G3 · Data Quality
-  Non-null key assertions
-  Value range checks
-  Referential integrity tests
-  DQ score threshold enforced
expect_column_values_to_not_
be_null(
column='customer_id')
expect_column_values_to_be_b
etween(
column='total_amount',
min=0)
## Great Expectations · Deequ
## G4 · Shadow Deployment
-  New pipeline runs in parallel
-  Outputs compared vs legacy
-  Match confirmed → promote
-  24h observation window
shadow_result =
new_pipeline.run(events)
legacy_result =
old_pipeline.run(events)
assert output_diff(shadow,
legacy) < 0.01
# < 1% variance → safe to
promote
Azure Traffic Manager · output diff
All 4 gates pass  →  Pipeline promoted to Zone 8 CI/CD  |  Any gate fails  →  blocked, engineer receives full gate report with diff
INCIDENT RESPONSE  (e.g. pipeline fails at 2AM)
-  ADF automatic retry (3 attempts, exponential backoff)
-  Alert fired via Azure Monitor → on-call notification
•Rollback to previous Git-versioned pipeline version
## PRE-DEPLOYMENT VALIDATION
·  Automated gates · No pipeline promoted without passing all checks

The final mile —all generated artifacts are committed to Git, promoted through staged deployments, and registered in Apache Atlas. Every pipeline has a
complete audit trail.
Azure DevOps Pipeline
•build → test → staging → producƟon
-  Approval gates between stages
-  Artifacts versioned in Git
-  Terraform apply on infra changes
-  ADF ARM template deployment
stages: build | test |
deploy_staging | deploy_prod
approval: required before
deploy_prod
artifact: pyspark/ sql/ terraform/
adf/ .yml
## Git Repository
-  Full artifact scaffold committed
-  PySpark · SQL · Terraform · ADF · YAML
-  Complete version history maintained
-  Feature → main → release branching
-  Rollback via git revert at any time
branch: feature/orders_v1
→ PR review → main
→ release/2024-Q2
artifacts: /pyspark /sql /terraform
## /adf /devops
## Production Promotion
-  Shadow match confirmed → promote
-  Lineage written to Apache Atlas
-  Audit: who · when · input · output
-  Key Vault secrets rotated on deploy
-  Azure Monitor dashboards updated
atlas.register_pipeline(pipeline_id,
cir)
audit_log.write(user, timestamp,
input_hash)
monitor.create_dashboard(pipeline_id
## )
keyvault.rotate_secrets(pipeline_sco
pe)
## END-TO-END BUILD-TIME FLOW
## User
## Inputs
## →
## AI
## Interpret
## →
## CIR
## Generated
## →
## Validation
## 5 Levels
## →
## DAG
## Planner
## →
## Code
## Gen
## →
## QA
## Gates
## →
## CI/CD
## Deploy
AI (GPT-4/5) is confined to Zone 2 only · never generates executable code · CIR is the
boundary
DeterminisƟc templates (Jinja2 / HCL) produce all runnable arƟfacts · idenƟcal CIR → idenƟcal
output
CI/CD DEPLOYMENT  ·  Azure DevOps · ArƟfact commit · Staging → ProducƟon promoƟon



Zone 1 · Live Data SourcesZone 2 · Federated AdaptersZone 3 · Canonical EnvelopeZone 4 · Streaming Engine
Zone 5 · Runtime Validation & DQZone 6 · JSON OutputZone 7 · Multi-Format Sinks
Executes Phase 1 generated code · real event data · Structured Streaming · stateful processing · JSON-first canonical output
Run-Time · Real-Time Streaming Architecture

All live sources were pre-configured by build-time CI/CD —at runtime adapters simply consume events. No AI calls, no config changes. Consumer offsets, DLQ
routing, and retry policies are all pre-wired.
## Azure Event Hubs
-   Kafka-compatible stream
-   JSON / Avro live events
-   Offset: latest (streaming)
-   Consumer group isolation
-   topic: orders · lag monitored
confluent-kafka-python · Avro registry
## Azure Service Bus
-   JMS-compatible queue
-   At-least-once delivery
-   FIFO sessions enabled
-   Peek-lock for processing
-   complete() on ack · abandon() on
fail
azure-servicebus SDK
REST API / Webhooks
-   Azure APIM gateway
-   Azure Functions poller
-   Push events via webhook
-   OAuth2 / API key auth
-   Pagination handled · retry: 3×
httpx · Azure Functions · APIM
Azure SQL / CDC
-   Row-level change capture
## •   Debezium → Service Bus
-   op: insert / update / delete
-   transaction_id preserved
-   before/after values extracted
Debezium · azure-servicebus SDK
Dead Letter Queue (DLQ)
schema mismatch · parse failure · error envelope · replay available —Service Bus
## DLQ
LIVE KAFKA EVENT — arriving at runtime
{"id":"A123","customer_id":"C99",
"items":[{"sku":"X1","qty":2},{"sku":"X2","qty":1}],
"ts":1705312200000,"status":"ACTIVE","region":"APAC"}
Runtime note: No AI calls at Zone 1. All connectors are deterministic and pre-configured by build-time artifacts.
Zone 1: LIVE DATA SOURCES
Real-time events · Adapters deployed by Build-Time CI/CD

Each source type has a dedicated adapter. One job: deserialise, validate, normalise into the Canonical Envelope. Adapters never transform data —they only
parse. All four converge into a single contract before Zone 3.
## Event Hubs Adapter
-   Avro deserialise · schema lookup
-   Offset commit on success only
-   Consumer group isolation
-   Schema registry version pin
-   Document Analyzer: extract fields
from PDF/Word attachments
fastavro · schema_registry_client
from fastavro import
schemaless_reader
msg = schemaless_reader(raw,
avro_schema)
env = CanonicalEnvelope(**msg)
## Service Bus Adapter
-   Pydantic parser model applied
-   Custom type inference per field
-   Null-handling / coerce logic
-   Peek-lock → complete on ack
•abandon() on parse fail → DLQ aŌer 3
retries
azure-servicebus · pydantic v2
class OrderMsg(BaseModel):
order_id:str;
amount:float=0.0
ts:datetime;
region:Optional[str]
API / Webhook Adapter
-   Pydantic validation layers
-   Semantic flattening via jmespath
-   Pagination cursor management
-   HMAC signature verification
-   Codex: semantic field mapping when
API schema is ambiguous
pydantic · jmespath · httpx
mapped = jmespath.search(expr,
payload)
env = APIEnvelope(**mapped)
# Codex assists on ambiguous
schemas
CDC Adapter
-   before/after value extraction
-   op-type normalise: I / U / D
-   transaction_id preserved
-   Schema evolution via registry
-   SCD Type 2 pattern from RAG pattern
library (build-time)
Debezium · azure-servicebus SDK
op = msg['op']  # I=insert
## U=update D=delete
after = msg.get('after', {})
apply_scd2(after, op, tx_id)
All 4 adapters converge  →  single Canonical Envelope  →  Zone 3 (transformaƟon engine reads only this format —source type irrelevant downstream)
RunƟme AI: Codex → semanƟc field mapping in API adapter (ambiguous schemas only)  ·  Document Analyzer → PDFs/Word at Blob adapter  ·  No GPT-4 · No CIR inference · No code
generation
Zone 2: FEDERATED ADAPTERS
Pydanticparser models · Databricks / AKS / Azure Functions runtime

Every adapter —Kafka, Service Bus, REST API, or CDC —normalises into this single envelope before any transformation. The engine is source-agnostic by
design: it never knows where the event came from.
## Source Decoupling
Engine never knows the source. Kafka,
CDC, API → same format.
## Uniform Parsing
One parsing contract for all downstream
consumers —no source-specific
branches.
## Schema Versioned
schema_version enables safe schema
evolution without pipeline restarts.
## Confidence Tracked
confidence (0–1) propagates AI-assist
quality. errors[] captures parse
warnings.
CANONICAL ENVELOPE STRUCTURE  (all sources →this identical format)
## { "pipeline_id": "orders_v1",
## "mode": "streaming",
## "source_type": "event_hubs",
## "schema_version": "2.1",
"ingestion_ts": "2024-01-15T10:30:00Z",
## "confidence": 1.0,
## "errors": [] }
## "payload": {
"order_id": "A123",
"customer_id": "C99",
"region": "APAC",
"items": [{"sku":"X1","qty":2}],
## "ts": 1705312200000,
## "amount": 340.00 } }
Zone 3: CANONICAL ENVELOPE
All adapters emit this identical JSON · Transformation engine reads only this format

## SOURCE →ENVELOPE MAPPING
Toolpayload originsource_typeSource
fastavro + schema registryAvro deserialized payloadevent_hubsKafka / Event Hubs
azure-servicebus SDKJSON body after peek-lockservice_busService Bus / JMS
httpx + jmespathjmespath-flattened responseapiREST API / Webhook
Debezium connectorafter-image + op typecdcSQL CDC / Debezium
Zone 3: CANONICAL ENVELOPE

This is where the build-time generated PySpark code runs. The engine executes exactly the code produced by Zone 6 (Code Generation) at build-time —
deterministic, no AI involved. Every micro-batch is a fresh execution.
## Structured Streaming Core
## •  Databricks Structured Streaming
-  Micro-batch: trigger every 10 seconds
-  Watermark: 10 min event-time lag
-  Checkpoint → ADLS Gen2
-  Stateful Pandas UDFs applied
pyspark · Databricks Runtime 14 · Delta Live Tables
df = spark.readStream.format("kafka")
## .option("subscribe","orders")
.option("startingOffsets","latest")
## .load()
Real-Time Transformations
-  filter: amount > 100  (Phase 1 code)
-  Stream-stream join on customer_id
-  Windowed agg: 5 min tumbling window
-  explode(items) → one row per SKU
-  Enrich: broadcast join ref_table
pyspark · F.explode · F.window · broadcast()
df.filter(col("amount")>100)
.withWatermark("ts","10 minutes")
.groupBy(window("ts","5
min"),"region")
## .agg(sum("amount"))
## State Management & Checkpointing
-  Stateful ops: join state in memory
-  Checkpoint every micro-batch
-  Recovery: restart from last checkpoint
-  Late data handled via watermark
-  Exactly-once via Delta Lake ACID
ADLS Gen2 checkpoints · Delta Lake · Spark state store
.option("checkpointLocation",
## "/mnt/checkpoints/orders_v1")
.option("failOnDataLoss","false")
## .start()
MICRO-BATCH EXECUTION CYCLE  (every 10 seconds)
## Read Kafka
offset
## Deserialise
+ validate
## Filter · Join
Window agg
## Write
## Delta Lake
## Commit
checkpoint
No AI inference at runtime in Zone 4 —PySpark code was generated at build-time. Runtime = pure deterministic execution.
Zone 4: STREAMING TRANSFORMATION ENGINE
Executes Phase 1 generated PySpark · No AI inference at runtime

Three parallel quality gates run inline after every transformation micro-batch, before any data is written. A violation at any gate routes the offending rows to
DLQ —the batch is never partially written.
## Schema Validation Gate
-  Output JSON vs target schema
-  Field presence + type assertions
-  Row counts vs source ±5%
-  DLQ backlog → Azure Monitor alert
jsonschema · Great Expectations streaming
validator =
Draft7Validator(target_schema)
errs =
list(validator.iter_errors(row))
if errs: route_to_dlq(row, errs)
assert row_delta < 0.05  # ±5%
tolerance
## Data Quality Assertions
-  non-null: order_id · customer_id
-  amount > 0 · region not empty
-  ts within last 24 h (late data check)
•fail batch → DLQ on violaƟon
Great Expectations · Deequ streaming suite
expect_column_not_null('order_id')
expect_column_not_null('customer_id')
expect_column_values_between(
'amount', min_value=0)
## Observability & Alerting
-  pipeline_complete event → Service Bus
-  Consumer lag monitored per partition
-  Azure Monitor: DLQ spike · job failure
-  Apache Atlas: runtime lineage written
azure-monitor · Purview SDK · azure-servicebus
monitor.emit('dlq_count', dlq_n)
atlas.log_lineage(src, xform, sink)
sbus.send(pipeline_complete_event)
alert_if(consumer_lag > threshold)
## PER-MICRO-BATCH DQ DECISION FLOW
## Micro-batch
complete
## Schema
validation
## DQ
assertions
## Observability
metrics
## PASS →
Delta write
## FAIL →
DLQ + alert
Late-arrival handling: watermark (10 min) absorbs delayed events. Beyond watermark → DLQ with late_arrival flag. ACID guarantee:no partial batch writes.
Zone 5: RUNTIME VALIDATION & DATA QUALITY  ·  Inline · Per micro-batch · Fail-fast before write

After all Zone 5 quality gates pass, every micro-batch produces a master canonical JSON. This single JSON fans out to all downstream sinks in Zone 7 —no re-
processing, no re-transformation ever.
JSON Serialisation
•All transformaƟon output → JSON first
-  RFC 8259 · UTF-8 encoded
-  Envelope wrapper preserved
-  orjson for high-throughput serialisation
orjson · pyspark df.toJSON()
import orjson
json_bytes =
orjson.dumps(row.asDict())
# RFC 8259 · UTF-8 · envelope intact
## Delta Lake Write
-  ACID transaction per micro-batch
-  Partitioned by date / region
-  ADLS Gen2 curated zone
-  Exactly-once guarantee
-  Time travel & rollback enabled
delta-rs · pyarrow · ADLS Gen2
df.writeStream.format("delta")
.outputMode("append")
.partitionBy("date","region")
## .start("/mnt/curated/orders")
## Lineage & Audit
-  Micro-batch lineage → Apache Atlas
•source → transform → sink chain wriƩen
-  Azure Monitor custom metrics emitted
-  Audit: batch_id · row_count · latency
Apache Atlas SDK · azure-monitor-query
atlas.create_process(
inputs=[src_entity],
outputs=[sink_entity])
monitor.track_metric('rows_written',
n)
CANONICAL JSON OUTPUT  (2 rows from 1 Kafka message — explode + windowed agg per region)
{"order_id":"A123","sku":"X1","qty":2,"region":"APAC","ts":"2024-01-15T10:30:00Z","total_amount":340.0}
{"window":"10:25-10:30","region":"APAC","total":8200.50}   ← windowed aggregation result
# 1 Kafka message → 2 output rows (explode) + 1 aggregation row per window/region
JSON-first benefit: master JSON emitted per micro-batch → fan out to any sink on-demand. Delta Lake ACID = exactly-once per micro-batch. Zone 7 adapters are thin converters
—zero transformation logic.
Zone 6: JSON OUTPUT CONSOLIDATION  ·  Canonical format · All micro-batches · RFC 8259 · UTF-8

Zone 7 receives the canonical JSON from Zone 6 and fans it out simultaneously to all configured sinks. Each adapter is a thinformat converter only —no
transformation logic. Adding a new sink = one new adapter, zero pipeline rewrites.
Relational DB
-   JSON rows → SQL INSERT
-   Upsert via primary key
merge
-   Azure SQL / Synapse DW
SQLAlchemy · pyodbc
conn.execute(
## 'INSERT INTO
orders', row)
# MERGE for upsert
## Kafka / Event Hubs
-   JSON → downstream
topic
-   orders_clean_v1
published
-   Further streaming
consumers
confluent-kafka-python
producer.produce(
## 'orders_clean_v1',
orjson.dumps(row))
Parquet / ADLS Lake
-   JSON → columnar Parquet
-   Partitioned by date /
region
-   ADLS Gen2 prefix
structure
pyarrow · delta-rs
pq.write_table(table,
## '/curated/date=2024',
filesystem=adls_fs)
NoSQL / Search
•NaƟve JSON → direct
push
-   Cosmos DB / Elastic index
-   Full-text search enabled
azure-cosmos · elasticsearch-py
container.upsert_item
## (row)
# — or —
es.index(index='order
s', body=row)
REST API / Webhook
-   JSON POST to
downstream
-   Retry + exponential
backoff
-   HMAC signature on
payload
httpx · tenacity · azure-apim
## @retry(stop=stop_afte
r_attempt(3))
def post(url,
payload):
httpx.post(url,
json=payload)
JSON fan-out: one Zone 6 canonical JSON → all 5 sinks in parallel  ·  Adding a new sink = new thin adapter only, zero pipeline rewrite
## END-TO-END RUNTIME FLOW
## Live
## Sources
## Federated
## Adapters
## Canonical
## Envelope
## Streaming
## Engine
## Runtime
## Validation
## JSON
## Output
## Sink
## Distribution
Zone 7: MULTI-FORMAT SINK DISTRIBUTION
JSON →consumer-specific format · Thin adapters · No re-processing

Limitations Faced and How Addressed
## 
Content: Teams should explain the challenges or limitations they encountered, such as:
o
Data availability issues.
o
Technical constraints.
o
Time or resource limitations.
o
Teams should also explain how they addressed or overcame these challenges, such as using data modeling techniques,
alternative solutions, or making trade-offs in certain areas.

## Other Relevant Details
## 
Content: This slide should include any additional information that doesn’t fit into the other categories but is still important.
o
Examples might include acknowledgments, tools used that were not previously mentioned, or insights that were gained
during the process.

## Thank You !
## Thank You
## 42
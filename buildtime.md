<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1400 2100" width="1400" height="2100">
<defs>
<style>
.ttl{font:bold 20px system-ui;fill:#fff;text-anchor:middle}
.sub{font:13px system-ui;fill:#93c5fd;text-anchor:middle}
.zh{font:bold 13px system-ui;fill:#fff;text-anchor:middle;letter-spacing:1px}
.bt{font:bold 15px system-ui;fill:#0f766e;text-anchor:middle}
.btp{font:bold 15px system-ui;fill:#6d28d9;text-anchor:middle}
.bts{font:bold 15px system-ui;fill:#1e3a8a;text-anchor:middle}
.bs{font:12px system-ui;fill:#115e59;text-anchor:middle}
.bsp{font:12px system-ui;fill:#5b21b6;text-anchor:middle}
.tx{font:12px system-ui;fill:#334155;text-anchor:middle}
.tl{font:11px system-ui;fill:#e2e8f0;text-anchor:middle}
.cd{font:12px ui-monospace;fill:#34d399}
.cm{font:11px ui-monospace;fill:#94a3b8}
.ck{font:12px ui-monospace;fill:#93c5fd}
.cv{font:12px ui-monospace;fill:#eff6ff}
.tt{font:12px ui-monospace;fill:#ccfbf1;text-anchor:middle}
.ttp{font:12px ui-monospace;fill:#ddd6fe;text-anchor:middle}
</style>
<marker id="at" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0,8 3,0 6" fill="#0d9488"/></marker>
<marker id="ab" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0,8 3,0 6" fill="#1e3a8a"/></marker>
<marker id="ap" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0,8 3,0 6" fill="#7c3aed"/></marker>
<marker id="ag" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0,8 3,0 6" fill="#059669"/></marker>
</defs>
<rect width="1400" height="2100" fill="#f8fafc"/>

<!-- HEADER -->
<rect x="40" y="15" width="1320" height="65" fill="#134e4a" rx="8"/>
<text x="700" y="42" class="ttl">AIGEN — Build Time · Low-Level Architecture</text>
<text x="700" y="63" class="sub">User input → AI interpretation → CIR → DAG → Code generation → Validation → Azure DevOps CI/CD deployment</text>

<!-- ═══════════════════════════════════════════════════════════ -->
<!-- ZONE 1 — USER INPUTS -->
<!-- ═══════════════════════════════════════════════════════════ -->
<rect x="40" y="95" width="1320" height="24" fill="#0f766e" rx="4"/>
<text x="700" y="112" class="zh">ZONE 1 — USER INPUTS (lineage documents · source/sink metadata · target schema)</text>

<rect x="40" y="130" width="300" height="155" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="190" y="155" class="bt">Lineage Document</text>
<text x="190" y="173" class="bs">JSON or natural language</text>
<text x="190" y="191" class="bs">transformation intent</text>
<text x="190" y="209" class="bs">field mappings, business rules</text>
<text x="190" y="227" class="bs">join / filter / agg descriptions</text>
<rect x="52" y="242" width="276" height="18" fill="#115e59" rx="4"/>
<text x="190" y="255" class="tt">JSON · PDF · Word (Document Analyzer)</text>

<rect x="360" y="130" width="300" height="155" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="510" y="155" class="bt">Source Metadata</text>
<text x="510" y="173" class="bs">Kafka topic · REST API config</text>
<text x="510" y="191" class="bs">JMS queue · DB connector</text>
<text x="510" y="209" class="bs">schema registry references</text>
<text x="510" y="227" class="bs">connection strings (Key Vault ref)</text>
<rect x="372" y="242" width="276" height="18" fill="#115e59" rx="4"/>
<text x="510" y="255" class="tt">JSON config · YAML connector spec</text>

<rect x="680" y="130" width="300" height="155" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="830" y="155" class="bt">Target Schema</text>
<text x="830" y="173" class="bs">destination field definitions</text>
<text x="830" y="191" class="bs">types · nullable flags</text>
<text x="830" y="209" class="bs">primary keys · partitioning</text>
<text x="830" y="227" class="bs">Parquet / SQL / JSON shape</text>
<rect x="692" y="242" width="276" height="18" fill="#115e59" rx="4"/>
<text x="830" y="255" class="tt">JSON Schema · OpenAPI spec</text>

<rect x="1000" y="130" width="360" height="155" fill="#fef2f2" stroke="#ef4444" stroke-width="2" rx="6"/>
<text x="1180" y="155" class="bt" style="fill:#b91c1c">Input Quality Gate</text>
<text x="1180" y="173" class="bs" style="fill:#991b1b">schema completeness check</text>
<text x="1180" y="191" class="bs" style="fill:#991b1b">PII redaction before LLM</text>
<text x="1180" y="209" class="bs" style="fill:#991b1b">prompt injection scan</text>
<text x="1180" y="227" class="bs" style="fill:#991b1b">confidence pre-score assigned</text>
<rect x="1012" y="242" width="336" height="18" fill="#7f1d1d" rx="4"/>
<text x="1180" y="255" class="tt">presidio · regex · JSON schema validator</text>

<!-- raw input example -->
<rect x="40" y="298" width="1320" height="48" fill="#064e3b" rx="6"/>
<text x="55" y="318" class="cm" style="fill:#a7f3d0;font-style:italic">Sample lineage input (JSON):</text>
<text x="55" y="337" class="cd">{"pipeline":"orders_v1","sources":["kafka:orders","sql:customers"],"transforms":[{"op":"filter","expr":"amount > 100"},{"op":"join","on":"customer_id"},{"op":"agg","groupBy":["region"],"metric":"sum(amount)"}],"sink":"adls:curated"}</text>

<!-- arrows Z1→Z2 -->
<path d="M 190 355 L 190 410" fill="none" stroke="#0d9488" stroke-width="2" marker-end="url(#at)"/>
<path d="M 510 355 L 510 410" fill="none" stroke="#0d9488" stroke-width="2" marker-end="url(#at)"/>
<path d="M 830 355 L 830 410" fill="none" stroke="#0d9488" stroke-width="2" marker-end="url(#at)"/>
<path d="M 1180 355 L 1180 425 L 700 425 L 700 480" fill="none" stroke="#0d9488" stroke-width="2" marker-end="url(#at)"/>

<!-- ═══════════════════════════════════════════════════════════ -->
<!-- ZONE 2 — AI INTERPRETATION LAYER -->
<!-- ═══════════════════════════════════════════════════════════ -->
<rect x="40" y="420" width="1320" height="24" fill="#7c3aed" rx="4"/>
<text x="700" y="437" class="zh">ZONE 2 — AI INTERPRETATION LAYER (design-time only · Azure OpenAI GPT-4/5 · structured JSON output · no code generated)</text>

<rect x="40" y="456" width="410" height="180" fill="#faf5ff" stroke="#7c3aed" stroke-width="2" rx="6"/>
<text x="245" y="480" class="btp">RAG Pattern Retrieval</text>
<text x="245" y="498" class="bsp">embed input → Azure AI Search</text>
<text x="245" y="516" class="bsp">top-K similarity retrieval</text>
<text x="245" y="534" class="bsp">abstract pattern matched</text>
<text x="245" y="552" class="bsp">few-shot context injected to prompt</text>
<text x="245" y="570" class="bsp">confidence score elevated on match</text>
<rect x="52" y="584" width="386" height="18" fill="#4c1d95" rx="4"/>
<text x="245" y="597" class="ttp">Azure AI Search · text-embedding-ada-002 · cosine sim</text>
<rect x="52" y="606" width="386" height="20" fill="#3b0764" rx="4"/>
<text x="245" y="620" class="ttp">Pattern: sum(&lt;metric_field&gt;) GROUP BY &lt;entity_id&gt; — matched at 0.94</text>

<rect x="465" y="456" width="470" height="180" fill="#faf5ff" stroke="#7c3aed" stroke-width="2" rx="6"/>
<text x="700" y="480" class="btp">Azure OpenAI Inference</text>
<text x="700" y="498" class="bsp">GPT-4o for complex lineage</text>
<text x="700" y="516" class="bsp">GPT-4o-mini for simple transforms</text>
<text x="700" y="534" class="bsp">function calling → JSON schema output</text>
<text x="700" y="552" class="bsp">self-consistency: two runs compared</text>
<text x="700" y="570" class="bsp">mismatch → low-confidence flag</text>
<rect x="477" y="584" width="446" height="18" fill="#4c1d95" rx="4"/>
<text x="700" y="597" class="ttp">azure-openai · function_calling · response_format: json_object</text>
<rect x="477" y="606" width="446" height="20" fill="#3b0764" rx="4"/>
<text x="700" y="620" class="ttp">model: gpt-4o · temperature: 0 · max_tokens: 4096 · confidence: 0.92</text>

<rect x="950" y="456" width="410" height="180" fill="#faf5ff" stroke="#7c3aed" stroke-width="2" rx="6"/>
<text x="1155" y="480" class="btp">Semantic Cache</text>
<text x="1155" y="498" class="bsp">embed input → cosine similarity check</text>
<text x="1155" y="516" class="bsp">&gt;95% match → return cached CIR</text>
<text x="1155" y="534" class="bsp">no LLM call if cache hit</text>
<text x="1155" y="552" class="bsp">Azure Cache for Redis (TTL 24h)</text>
<text x="1155" y="570" class="bsp">cost optimisation: skip token spend</text>
<rect x="962" y="584" width="386" height="18" fill="#4c1d95" rx="4"/>
<text x="1155" y="597" class="ttp">azure-redis · numpy cosine · hashlib SHA-256</text>
<rect x="962" y="606" width="386" height="20" fill="#3b0764" rx="4"/>
<text x="1155" y="620" class="ttp">CACHE HIT → skip to Zone 3 CIR directly</text>

<!-- converge arrows Z2→Z3 -->
<path d="M 245 636 L 245 680 L 700 680 L 700 720" fill="none" stroke="#7c3aed" stroke-width="2" marker-end="url(#ap)"/>
<path d="M 700 636 L 700 720" fill="none" stroke="#7c3aed" stroke-width="2" marker-end="url(#ap)"/>
<path d="M 1155 636 L 1155 680 L 700 680" fill="none" stroke="#7c3aed" stroke-width="1.5" stroke-dasharray="6 4"/>

<!-- ═══════════════════════════════════════════════════════════ -->
<!-- ZONE 3 — CIR -->
<!-- ═══════════════════════════════════════════════════════════ -->
<rect x="40" y="730" width="1320" height="24" fill="#1e3a8a" rx="4"/>
<text x="700" y="747" class="zh">ZONE 3 — CANONICAL INTERMEDIATE REPRESENTATION · CIR (AI output · engine-agnostic contract · validated before use)</text>

<rect x="40" y="766" width="1320" height="185" fill="#eff6ff" stroke="#2563eb" stroke-width="2" rx="8"/>
<text x="700" y="790" class="bts">CIR is the single contract between AI interpretation and deterministic code generation — AI never writes code</text>
<rect x="60" y="802" width="620" height="120" fill="#1e3a8a" rx="6"/>
<text x="80" y="826" class="ck">{ "pipelineId": <tspan class="cv">"orders_v1"</tspan>, "mode": <tspan class="cv">"streaming"</tspan>,</text>
<text x="80" y="846" class="ck">  "sources": [{"id":"kafka_orders","type":"kafka","topic":"orders"}],</text>
<text x="80" y="866" class="ck">  "transformations": [{"type":"filter","condition":"amount &gt; 100"},</text>
<text x="80" y="886" class="ck">    {"type":"join","joinType":"inner","on":"customer_id"},</text>
<text x="80" y="906" class="ck">    {"type":"aggregate","groupBy":["region"],"agg":{"total":"sum(amount)"}}],</text>
<text x="80" y="926" class="ck">  "metadata": { "confidence": <tspan class="cv">0.92</tspan>, "ragPattern": <tspan class="cv">"agg_v2"</tspan> }}</text>
<rect x="700" y="802" width="640" height="120" fill="#1e3a8a" rx="6"/>
<text x="720" y="826" class="ck">  "sinks": [{"id":"adls_curated","type":"adls","path":"/curated/orders"}],</text>
<text x="720" y="846" class="ck">  "nodes": ["filter_orders", "join_customers", "agg_region"],</text>
<text x="720" y="866" class="ck">  "edges": [["filter_orders","join_customers"],["join_customers","agg_region"]],</text>
<text x="720" y="886" class="ck">  "parallelism": { "filter_orders": "independent",</text>
<text x="720" y="906" class="ck">                   "agg_region": "depends_on: join_customers" },</text>
<text x="720" y="926" class="ck">  "validated": <tspan class="cv">true</tspan>, "version": <tspan class="cv">"2.1"</tspan> }</text>
<text x="700" y="942" class="bts" style="font-size:12px">Identical CIR → identical code every time · deterministic by design · supports PySpark · SQL · Terraform · ADF · Airflow</text>

<path d="M 700 951 L 700 985" fill="none" stroke="#0d9488" stroke-width="2" marker-end="url(#at)"/>

<!-- ═══════════════════════════════════════════════════════════ -->
<!-- ZONE 4 — VALIDATION & GUARDRAILS -->
<!-- ═══════════════════════════════════════════════════════════ -->
<rect x="40" y="995" width="1320" height="24" fill="#1e3a8a" rx="4"/>
<text x="700" y="1012" class="zh">ZONE 4 — VALIDATION &amp; GUARDRAILS (5-level pipeline · CIR must pass all levels before code generation starts)</text>

<rect x="40" y="1030" width="244" height="155" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="162" y="1054" class="bt">L1 · Syntax</text>
<text x="162" y="1072" class="bs">JSON schema enforcement</text>
<text x="162" y="1090" class="bs">required field presence</text>
<text x="162" y="1108" class="bs">type validation on all fields</text>
<text x="162" y="1126" class="bs">enum constraints checked</text>
<rect x="52" y="1140" width="220" height="18" fill="#115e59" rx="4"/>
<text x="162" y="1153" class="tt">jsonschema · pydantic v2</text>

<rect x="298" y="1030" width="244" height="155" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="420" y="1054" class="bt">L2 · Semantic</text>
<text x="420" y="1072" class="bs">field existence across schemas</text>
<text x="420" y="1090" class="bs">join type compatibility</text>
<text x="420" y="1108" class="bs">agg correctness check</text>
<text x="420" y="1126" class="bs">type alignment enforcement</text>
<rect x="310" y="1140" width="220" height="18" fill="#115e59" rx="4"/>
<text x="420" y="1153" class="tt">custom semantic validator</text>

<rect x="556" y="1030" width="244" height="155" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="678" y="1054" class="bt">L3 · DAG</text>
<text x="678" y="1072" class="bs">cycle detection in graph</text>
<text x="678" y="1090" class="bs">orphan node identification</text>
<text x="678" y="1108" class="bs">missing input references</text>
<text x="678" y="1126" class="bs">parallel path verification</text>
<rect x="568" y="1140" width="220" height="18" fill="#115e59" rx="4"/>
<text x="678" y="1153" class="tt">networkx · topological sort</text>

<rect x="814" y="1030" width="244" height="155" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="936" y="1054" class="bt">L4 · Policy</text>
<text x="936" y="1072" class="bs">no SELECT * permitted</text>
<text x="936" y="1090" class="bs">scoped IAM roles only</text>
<text x="936" y="1108" class="bs">no raw PII in outputs</text>
<text x="936" y="1126" class="bs">zone cross-join restrictions</text>
<rect x="826" y="1140" width="220" height="18" fill="#115e59" rx="4"/>
<text x="936" y="1153" class="tt">OPA (Open Policy Agent)</text>

<rect x="1072" y="1030" width="288" height="155" fill="#faf5ff" stroke="#7c3aed" stroke-width="2" rx="6"/>
<text x="1216" y="1054" class="btp">L5 · Self-Consistency</text>
<text x="1216" y="1072" class="bsp">two independent AI-generated CIRs</text>
<text x="1216" y="1090" class="bsp">diff comparison on node types</text>
<text x="1216" y="1108" class="bsp">mismatch → low-confidence flag</text>
<text x="1216" y="1126" class="bsp">score &lt; 0.85 → human gate</text>
<rect x="1084" y="1140" width="264" height="18" fill="#4c1d95" rx="4"/>
<text x="1216" y="1153" class="ttp">deepdiff · azure-openai (second pass)</text>

<!-- Pass arrow -->
<path d="M 700 1185 L 700 1218" fill="none" stroke="#0d9488" stroke-width="2" marker-end="url(#at)"/>
<text x="715" y="1208" class="bs" style="fill:#059669;font-weight:bold">all levels pass</text>

<!-- ═══════════════════════════════════════════════════════════ -->
<!-- ZONE 5 — DAG PLANNER -->
<!-- ═══════════════════════════════════════════════════════════ -->
<rect x="40" y="1228" width="1320" height="24" fill="#0f766e" rx="4"/>
<text x="700" y="1245" class="zh">ZONE 5 — TRANSFORMATION PLANNER · DAG ENGINE (CIR → execution graph · dependency resolution · parallelism)</text>

<rect x="40" y="1264" width="400" height="165" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="240" y="1288" class="bt">DAG Builder</text>
<text x="240" y="1306" class="bs">CIR nodes → DAG vertices</text>
<text x="240" y="1324" class="bs">CIR edges → dependencies</text>
<text x="240" y="1342" class="bs">topological sort → execution order</text>
<text x="240" y="1360" class="bs">parallel paths flagged for concurrency</text>
<rect x="52" y="1374" width="376" height="18" fill="#115e59" rx="4"/>
<text x="240" y="1387" class="tt">networkx · custom DAGEngine class</text>
<rect x="52" y="1396" width="376" height="20" fill="#064e3b" rx="4"/>
<text x="240" y="1410" class="tt">orders→filter_orders→join_node←customers→agg_node→sink</text>

<rect x="460" y="1264" width="480" height="165" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="700" y="1288" class="bt">DAG Execution Plan</text>
<text x="700" y="1306" class="bs">Step 1 (parallel): ingest orders + customers</text>
<text x="700" y="1324" class="bs">Step 2 (serial): filter_orders (amount &gt; 100)</text>
<text x="700" y="1342" class="bs">Step 3 (serial): join on customer_id</text>
<text x="700" y="1360" class="bs">Step 4 (serial): aggregate by region</text>
<rect x="472" y="1374" width="456" height="18" fill="#115e59" rx="4"/>
<text x="700" y="1387" class="tt">DAG JSON · ADF activity JSON · Airflow task dependencies</text>
<rect x="472" y="1396" width="456" height="20" fill="#064e3b" rx="4"/>
<text x="700" y="1410" class="tt">retries: 3 · timeout: 3600s · on_failure: dead_letter · parallel: true</text>

<rect x="960" y="1264" width="400" height="165" fill="#faf5ff" stroke="#7c3aed" stroke-width="2" rx="6"/>
<text x="1160" y="1288" class="btp">Human Review Gate</text>
<text x="1160" y="1306" class="bsp">triggered if confidence &lt; 0.85</text>
<text x="1160" y="1324" class="bsp">DAG visualisation rendered</text>
<text x="1160" y="1342" class="bsp">explainability report attached</text>
<text x="1160" y="1360" class="bsp">manual CIR override possible</text>
<rect x="972" y="1374" width="376" height="18" fill="#4c1d95" rx="4"/>
<text x="1160" y="1387" class="ttp">Azure DevOps approval gate · email notification</text>
<rect x="972" y="1396" width="376" height="20" fill="#3b0764" rx="4"/>
<text x="1160" y="1410" class="ttp">APPROVED → continue · REJECTED → back to Zone 2</text>

<path d="M 700 1429 L 700 1463" fill="none" stroke="#0d9488" stroke-width="2" marker-end="url(#at)"/>

<!-- ═══════════════════════════════════════════════════════════ -->
<!-- ZONE 6 — CODE GENERATION -->
<!-- ═══════════════════════════════════════════════════════════ -->
<rect x="40" y="1473" width="1320" height="24" fill="#0f766e" rx="4"/>
<text x="700" y="1490" class="zh">ZONE 6 — CODE GENERATION ENGINE (template engine only · deterministic · no AI inference · DAG node → artifact)</text>

<rect x="40" y="1509" width="250" height="165" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="165" y="1533" class="bt">PySpark Job</text>
<text x="165" y="1551" class="bs">Databricks batch + streaming</text>
<text x="165" y="1569" class="bs">filter / join / agg / explode</text>
<text x="165" y="1587" class="bs">Delta Lake write · checkpoints</text>
<rect x="52" y="1601" width="226" height="18" fill="#115e59" rx="4"/>
<text x="165" y="1614" class="tt">Jinja2 · pyspark template</text>
<rect x="52" y="1623" width="226" height="20" fill="#064e3b" rx="4"/>
<text x="165" y="1637" class="tt">df.filter(col("amount")&gt;100)</text>

<rect x="305" y="1509" width="250" height="165" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="430" y="1533" class="bt">SQL Pipeline</text>
<text x="430" y="1551" class="bs">Azure Synapse Analytics</text>
<text x="430" y="1569" class="bs">T-SQL transformations</text>
<text x="430" y="1587" class="bs">CTAS · external tables · ADLS</text>
<rect x="317" y="1601" width="226" height="18" fill="#115e59" rx="4"/>
<text x="430" y="1614" class="tt">Jinja2 · sql template</text>
<rect x="317" y="1623" width="226" height="20" fill="#064e3b" rx="4"/>
<text x="430" y="1637" class="tt">SELECT region, SUM(amount) …</text>

<rect x="570" y="1509" width="250" height="165" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="695" y="1533" class="bt">Terraform Scripts</text>
<text x="695" y="1551" class="bs">Azure infra-as-code</text>
<text x="695" y="1569" class="bs">Event Hub · ADLS · Databricks</text>
<text x="695" y="1587" class="bs">least-privilege IAM roles</text>
<rect x="582" y="1601" width="226" height="18" fill="#115e59" rx="4"/>
<text x="695" y="1614" class="tt">Terraform · HCL template</text>
<rect x="582" y="1623" width="226" height="20" fill="#064e3b" rx="4"/>
<text x="695" y="1637" class="tt">resource "azurerm_eventhub" {…}</text>

<rect x="835" y="1509" width="250" height="165" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="960" y="1533" class="bt">ADF Pipeline JSON</text>
<text x="960" y="1551" class="bs">orchestration control plane</text>
<text x="960" y="1569" class="bs">scheduling · dependencies</text>
<text x="960" y="1587" class="bs">retry policies · alerts</text>
<rect x="847" y="1601" width="226" height="18" fill="#115e59" rx="4"/>
<text x="960" y="1614" class="tt">Jinja2 · ADF ARM template</text>
<rect x="847" y="1623" width="226" height="20" fill="#064e3b" rx="4"/>
<text x="960" y="1637" class="tt">{"type":"Copy","retry":3,…}</text>

<rect x="1100" y="1509" width="260" height="165" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="1230" y="1533" class="bt">DevOps YAML</text>
<text x="1230" y="1551" class="bs">Azure DevOps pipeline</text>
<text x="1230" y="1569" class="bs">build · test · deploy stages</text>
<text x="1230" y="1587" class="bs">env promotion gates</text>
<rect x="1112" y="1601" width="236" height="18" fill="#115e59" rx="4"/>
<text x="1230" y="1614" class="tt">YAML template · azure-pipelines</text>
<rect x="1112" y="1623" width="236" height="20" fill="#064e3b" rx="4"/>
<text x="1230" y="1637" class="tt">stages: [build, test, deploy]</text>

<path d="M 700 1643 L 700 1678" fill="none" stroke="#059669" stroke-width="2" marker-end="url(#ag)"/>

<!-- ═══════════════════════════════════════════════════════════ -->
<!-- ZONE 7 — PRE-DEPLOYMENT VALIDATION -->
<!-- ═══════════════════════════════════════════════════════════ -->
<rect x="40" y="1688" width="1320" height="24" fill="#047857" rx="4"/>
<text x="700" y="1705" class="zh">ZONE 7 — PRE-DEPLOYMENT VALIDATION (automated gates · no pipeline promoted without passing all checks)</text>

<rect x="40" y="1724" width="298" height="145" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="189" y="1748" class="bt">Unit Tests</text>
<text x="189" y="1766" class="bs">auto-generated from CIR plan</text>
<text x="189" y="1784" class="bs">field mapping assertions</text>
<text x="189" y="1802" class="bs">null handling edge cases</text>
<rect x="52" y="1816" width="274" height="18" fill="#115e59" rx="4"/>
<text x="189" y="1829" class="tt">pytest · pyspark testing framework</text>

<rect x="352" y="1724" width="298" height="145" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="501" y="1748" class="bt">Dry Run (1% sample)</text>
<text x="501" y="1766" class="bs">execute on sampled dataset</text>
<text x="501" y="1784" class="bs">verify output shape + types</text>
<text x="501" y="1802" class="bs">row counts within ±5%</text>
<rect x="364" y="1816" width="274" height="18" fill="#115e59" rx="4"/>
<text x="501" y="1829" class="tt">Databricks ephemeral cluster</text>

<rect x="664" y="1724" width="298" height="145" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="813" y="1748" class="bt">Data Quality</text>
<text x="813" y="1766" class="bs">non-null key assertions</text>
<text x="813" y="1784" class="bs">value range checks</text>
<text x="813" y="1802" class="bs">referential integrity tests</text>
<rect x="676" y="1816" width="274" height="18" fill="#115e59" rx="4"/>
<text x="813" y="1829" class="tt">Great Expectations · Deequ</text>

<rect x="976" y="1724" width="384" height="145" fill="#faf5ff" stroke="#7c3aed" stroke-width="2" rx="6"/>
<text x="1168" y="1748" class="btp">Shadow Deployment</text>
<text x="1168" y="1766" class="bsp">new pipeline runs in parallel</text>
<text x="1168" y="1784" class="bsp">outputs compared vs legacy</text>
<text x="1168" y="1802" class="bsp">match confirmed → promote</text>
<rect x="988" y="1816" width="360" height="18" fill="#4c1d95" rx="4"/>
<text x="1168" y="1829" class="ttp">Azure Traffic Manager · output diff · 24h window</text>

<path d="M 700 1869 L 700 1903" fill="none" stroke="#059669" stroke-width="2" marker-end="url(#ag)"/>

<!-- ═══════════════════════════════════════════════════════════ -->
<!-- ZONE 8 — CI/CD DEPLOYMENT -->
<!-- ═══════════════════════════════════════════════════════════ -->
<rect x="40" y="1913" width="1320" height="24" fill="#047857" rx="4"/>
<text x="700" y="1930" class="zh">ZONE 8 — CI/CD DEPLOYMENT (Azure DevOps · artifact commit · staging → production promotion)</text>

<rect x="40" y="1949" width="400" height="110" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="240" y="1973" class="bt">Azure DevOps Pipeline</text>
<text x="240" y="1991" class="bs">build → test → staging → production</text>
<text x="240" y="2009" class="bs">approval gates between stages</text>
<text x="240" y="2027" class="bs">artifact versioned in Git</text>
<rect x="52" y="2038" width="376" height="18" fill="#115e59" rx="4"/>
<text x="240" y="2051" class="tt">azure-pipelines.yml · ARM deploy · terraform apply</text>

<rect x="460" y="1949" width="400" height="110" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="660" y="1973" class="bt">Git Repository</text>
<text x="660" y="1991" class="bs">full artifact scaffold committed</text>
<text x="660" y="2009" class="bs">PySpark · SQL · Terraform · ADF · YAML</text>
<text x="660" y="2027" class="bs">complete version history + audit trail</text>
<rect x="472" y="2038" width="376" height="18" fill="#115e59" rx="4"/>
<text x="660" y="2051" class="tt">Azure Repos · branch: feature → main → release</text>

<rect x="880" y="1949" width="480" height="110" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="1120" y="1973" class="bt">Production Promotion</text>
<text x="1120" y="1991" class="bs">shadow match confirmed → promote</text>
<text x="1120" y="2009" class="bs">lineage written to Apache Atlas</text>
<text x="1120" y="2027" class="bs">audit: who · when · input · output stored</text>
<rect x="892" y="2038" width="456" height="18" fill="#115e59" rx="4"/>
<text x="1120" y="2051" class="tt">Apache Atlas SDK · Azure Monitor · Key Vault secrets</text>

<!-- FOOTER -->
<rect x="40" y="2075" width="640" height="16" fill="#fef2f2" stroke="#ef4444" stroke-width="1" rx="4"/>
<text x="360" y="2087" class="tx" style="fill:#991b1b">AI (GPT-4/5) is confined to Zone 2 only · never generates executable code · CIR is the boundary</text>
<rect x="700" y="2075" width="660" height="16" fill="#ecfdf5" stroke="#059669" stroke-width="1" rx="4"/>
<text x="1030" y="2087" class="tx" style="fill:#047857">Deterministic templates (Jinja2 / HCL) produce all runnable artifacts · identical CIR → identical output</text>
</svg>

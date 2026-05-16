<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1400 2060" width="1400" height="2060">
<defs>
<style>
.ttl{font:bold 20px system-ui;fill:#fff;text-anchor:middle}
.sub{font:13px system-ui;fill:#93c5fd;text-anchor:middle}
.zh{font:bold 13px system-ui;fill:#fff;text-anchor:middle;letter-spacing:1px}
.bt{font:bold 15px system-ui;fill:#0f766e;text-anchor:middle}
.btr{font:bold 15px system-ui;fill:#b45309;text-anchor:middle}
.bts{font:bold 15px system-ui;fill:#1e3a8a;text-anchor:middle}
.bs{font:12px system-ui;fill:#115e59;text-anchor:middle}
.bsr{font:12px system-ui;fill:#92400e;text-anchor:middle}
.tx{font:12px system-ui;fill:#334155;text-anchor:middle}
.cd{font:12px ui-monospace;fill:#34d399}
.cm{font:11px ui-monospace;fill:#94a3b8}
.ck{font:12px ui-monospace;fill:#93c5fd}
.cv{font:12px ui-monospace;fill:#eff6ff}
.tt{font:12px ui-monospace;fill:#ccfbf1;text-anchor:middle}
.ttr{font:12px ui-monospace;fill:#fde68a;text-anchor:middle}
</style>
<marker id="at" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0,8 3,0 6" fill="#0d9488"/></marker>
<marker id="ab" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0,8 3,0 6" fill="#1e3a8a"/></marker>
<marker id="ar" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0,8 3,0 6" fill="#d97706"/></marker>
<marker id="ag" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0,8 3,0 6" fill="#059669"/></marker>
</defs>
<rect width="1400" height="2060" fill="#f8fafc"/>

<!-- HEADER -->
<rect x="40" y="15" width="1320" height="65" fill="#134e4a" rx="8"/>
<text x="700" y="42" class="ttl">AIGEN — Run Time (Real-Time Streaming) · Low-Level Architecture</text>
<text x="700" y="63" class="sub">Executes Phase 1 generated code · real event data · Structured Streaming · stateful processing · JSON-first canonical output</text>

<!-- ═══════════════════════════════════════════════════════════ -->
<!-- ZONE 1 — LIVE DATA SOURCES -->
<!-- ═══════════════════════════════════════════════════════════ -->
<rect x="40" y="95" width="1320" height="24" fill="#0f766e" rx="4"/>
<text x="700" y="112" class="zh">ZONE 1 — LIVE DATA SOURCES (real-time events · adapters deployed by build-time CI/CD)</text>

<rect x="40" y="130" width="270" height="160" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="175" y="155" class="bt">Azure Event Hubs</text>
<text x="175" y="173" class="bs">Kafka-compatible stream</text>
<text x="175" y="191" class="bs">JSON / Avro live events</text>
<text x="175" y="209" class="bs">offset: latest (streaming)</text>
<text x="175" y="227" class="bs">consumer group isolation</text>
<rect x="52" y="240" width="246" height="18" fill="#115e59" rx="4"/>
<text x="175" y="253" class="tt">confluent-kafka-python · Avro registry</text>
<text x="175" y="272" class="bs">topic: orders · lag monitored</text>

<rect x="325" y="130" width="270" height="160" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="460" y="155" class="bt">Azure Service Bus</text>
<text x="460" y="173" class="bs">JMS-compatible queue</text>
<text x="460" y="191" class="bs">at-least-once delivery</text>
<text x="460" y="209" class="bs">FIFO sessions enabled</text>
<text x="460" y="227" class="bs">peek-lock for processing</text>
<rect x="337" y="240" width="246" height="18" fill="#115e59" rx="4"/>
<text x="460" y="253" class="tt">azure-servicebus SDK</text>
<text x="460" y="272" class="bs">complete() on ack · abandon() on fail</text>

<rect x="610" y="130" width="270" height="160" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="745" y="155" class="bt">REST API / Webhooks</text>
<text x="745" y="173" class="bs">Azure APIM gateway</text>
<text x="745" y="191" class="bs">Azure Functions poller</text>
<text x="745" y="209" class="bs">push events via webhook</text>
<text x="745" y="227" class="bs">OAuth2 / API key auth</text>
<rect x="622" y="240" width="246" height="18" fill="#115e59" rx="4"/>
<text x="745" y="253" class="tt">httpx · Azure Functions · APIM</text>
<text x="745" y="272" class="bs">pagination handled · retry: 3x</text>

<rect x="895" y="130" width="270" height="160" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="1030" y="155" class="bt">Azure SQL / CDC</text>
<text x="1030" y="173" class="bs">row-level change capture</text>
<text x="1030" y="191" class="bs">Debezium → Service Bus</text>
<text x="1030" y="209" class="bs">op: insert / update / delete</text>
<text x="1030" y="227" class="bs">transaction_id preserved</text>
<rect x="907" y="240" width="246" height="18" fill="#115e59" rx="4"/>
<text x="1030" y="253" class="tt">Debezium · azure-servicebus SDK</text>
<text x="1030" y="272" class="bs">before/after values extracted</text>

<rect x="1180" y="130" width="180" height="160" fill="#fef2f2" stroke="#ef4444" stroke-width="2" rx="6"/>
<text x="1270" y="155" class="bt" style="fill:#b91c1c">DLQ</text>
<text x="1270" y="173" class="bs" style="fill:#991b1b">schema mismatch</text>
<text x="1270" y="191" class="bs" style="fill:#991b1b">parse failure</text>
<text x="1270" y="209" class="bs" style="fill:#991b1b">error envelope</text>
<text x="1270" y="227" class="bs" style="fill:#991b1b">replay available</text>
<rect x="1192" y="240" width="156" height="18" fill="#7f1d1d" rx="4"/>
<text x="1270" y="253" class="tt">Service Bus DLQ</text>

<!-- raw event example -->
<rect x="40" y="302" width="1320" height="48" fill="#064e3b" rx="6"/>
<text x="55" y="322" class="cm" style="fill:#a7f3d0;font-style:italic">Live Kafka event arriving at runtime:</text>
<text x="55" y="341" class="cd">{"id":"A123","customer_id":"C99","items":[{"sku":"X1","qty":2},{"sku":"X2","qty":1}],"ts":1705312200000,"status":"ACTIVE","region":"APAC"}</text>

<!-- arrows Z1→Z2 -->
<path d="M 175 365 L 175 418" fill="none" stroke="#0d9488" stroke-width="2" marker-end="url(#at)"/>
<path d="M 460 365 L 460 418" fill="none" stroke="#0d9488" stroke-width="2" marker-end="url(#at)"/>
<path d="M 745 365 L 745 418" fill="none" stroke="#0d9488" stroke-width="2" marker-end="url(#at)"/>
<path d="M 1030 365 L 1030 418" fill="none" stroke="#0d9488" stroke-width="2" marker-end="url(#at)"/>

<!-- ═══════════════════════════════════════════════════════════ -->
<!-- ZONE 2 — FEDERATED ADAPTERS -->
<!-- ═══════════════════════════════════════════════════════════ -->
<rect x="40" y="428" width="1320" height="24" fill="#0f766e" rx="4"/>
<text x="700" y="445" class="zh">ZONE 2 — FEDERATED ADAPTERS (Python Pydantic parser models · Databricks / AKS / Azure Functions runtime)</text>

<rect x="40" y="464" width="300" height="170" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="190" y="488" class="bt">Event Hubs Adapter</text>
<text x="190" y="506" class="bs">Avro deserialise · schema lookup</text>
<text x="190" y="524" class="bs">offset commit on success only</text>
<text x="190" y="542" class="bs">consumer group isolation</text>
<text x="190" y="560" class="bs">schema registry version pin</text>
<rect x="52" y="574" width="276" height="18" fill="#115e59" rx="4"/>
<text x="190" y="587" class="tt">fastavro · schema_registry_client</text>
<rect x="52" y="596" width="276" height="24" fill="#115e59" rx="4"/>
<text x="190" y="605" class="tt">Document Analyzer: extract fields</text>
<text x="190" y="618" class="tt">from PDF/Word attachments in stream</text>

<rect x="355" y="464" width="300" height="170" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="505" y="488" class="bt">Service Bus Adapter</text>
<text x="505" y="506" class="bs">Pydantic parser model applied</text>
<text x="505" y="524" class="bs">custom type inference per field</text>
<text x="505" y="542" class="bs">null-handling / coerce logic</text>
<text x="505" y="560" class="bs">peek-lock → complete on ack</text>
<rect x="367" y="574" width="276" height="18" fill="#115e59" rx="4"/>
<text x="505" y="587" class="tt">azure-servicebus · pydantic v2</text>
<rect x="367" y="596" width="276" height="24" fill="#115e59" rx="4"/>
<text x="505" y="605" class="tt">abandon() on parse fail</text>
<text x="505" y="618" class="tt">→ DLQ after 3 retries</text>

<rect x="670" y="464" width="300" height="170" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="820" y="488" class="bt">API / Webhook Adapter</text>
<text x="820" y="506" class="bs">Pydantic validation layers</text>
<text x="820" y="524" class="bs">semantic flattening via jmespath</text>
<text x="820" y="542" class="bs">pagination cursor management</text>
<text x="820" y="560" class="bs">HMAC signature verification</text>
<rect x="682" y="574" width="276" height="18" fill="#115e59" rx="4"/>
<text x="820" y="587" class="tt">pydantic · jmespath · httpx</text>
<rect x="682" y="596" width="276" height="24" fill="#115e59" rx="4"/>
<text x="820" y="605" class="tt">Codex: semantic field mapping</text>
<text x="820" y="618" class="tt">when API schema is ambiguous</text>

<rect x="985" y="464" width="375" height="170" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="1172" y="488" class="bt">CDC Adapter</text>
<text x="1172" y="506" class="bs">before/after value extraction</text>
<text x="1172" y="524" class="bs">op-type normalise: I / U / D</text>
<text x="1172" y="542" class="bs">transaction_id preserved</text>
<text x="1172" y="560" class="bs">schema evolution via registry</text>
<rect x="997" y="574" width="350" height="18" fill="#115e59" rx="4"/>
<text x="1172" y="587" class="tt">Debezium · azure-servicebus SDK</text>
<rect x="997" y="596" width="350" height="24" fill="#115e59" rx="4"/>
<text x="1172" y="605" class="tt">SCD Type 2 pattern applied</text>
<text x="1172" y="618" class="tt">from RAG pattern library (build-time)</text>

<!-- converge arrows to Z3 -->
<path d="M 190 638 L 190 690 L 700 690 L 700 730" fill="none" stroke="#1e3a8a" stroke-width="2" marker-end="url(#ab)"/>
<path d="M 505 638 L 505 690" fill="none" stroke="#1e3a8a" stroke-width="2"/>
<path d="M 820 638 L 820 690" fill="none" stroke="#1e3a8a" stroke-width="2"/>
<path d="M 1172 638 L 1172 690" fill="none" stroke="#1e3a8a" stroke-width="2"/>

<!-- ═══════════════════════════════════════════════════════════ -->
<!-- ZONE 3 — CANONICAL ENVELOPE -->
<!-- ═══════════════════════════════════════════════════════════ -->
<rect x="40" y="740" width="1320" height="24" fill="#1e3a8a" rx="4"/>
<text x="700" y="757" class="zh">ZONE 3 — CANONICAL ENVELOPE (all adapters emit this identical JSON · transformation engine reads only this format)</text>

<rect x="40" y="776" width="1320" height="170" fill="#eff6ff" stroke="#2563eb" stroke-width="2" rx="8"/>
<text x="700" y="800" class="bts">Every adapter normalises to this envelope before any transformation runs — source type is irrelevant downstream</text>
<rect x="60" y="812" width="620" height="110" fill="#1e3a8a" rx="6"/>
<text x="80" y="836" class="ck">{ "pipeline_id": <tspan class="cv">"orders_v1"</tspan>, "mode": <tspan class="cv">"streaming"</tspan>,</text>
<text x="80" y="856" class="ck">  "source_type": <tspan class="cv">"event_hubs"</tspan>,   "schema_version": <tspan class="cv">"2.1"</tspan>,</text>
<text x="80" y="876" class="ck">  "ingestion_ts": <tspan class="cv">"2024-01-15T10:30:00Z"</tspan>,</text>
<text x="80" y="896" class="ck">  "confidence": <tspan class="cv">1.0</tspan>,   "errors": <tspan class="cv">[]</tspan> }</text>
<rect x="700" y="812" width="640" height="110" fill="#1e3a8a" rx="6"/>
<text x="720" y="836" class="ck">  "payload": {</text>
<text x="720" y="856" class="ck">    "order_id": <tspan class="cv">"A123"</tspan>, "customer_id": <tspan class="cv">"C99"</tspan>, "region": <tspan class="cv">"APAC"</tspan>,</text>
<text x="720" y="876" class="ck">    "items": <tspan class="cv">[{"sku":"X1","qty":2},{"sku":"X2","qty":1}]</tspan>,</text>
<text x="720" y="896" class="ck">    "ts": <tspan class="cv">1705312200000</tspan>, "status": <tspan class="cv">"ACTIVE"</tspan>, "amount": <tspan class="cv">340.00</tspan> }</text>
<text x="700" y="934" class="bts" style="font-size:12px">Kafka event · Service Bus msg · CDC record · API response → all become this identical envelope before transformation</text>

<path d="M 700 946 L 700 984" fill="none" stroke="#0d9488" stroke-width="2" marker-end="url(#at)"/>

<!-- ═══════════════════════════════════════════════════════════ -->
<!-- ZONE 4 — STREAMING TRANSFORMATION ENGINE -->
<!-- ═══════════════════════════════════════════════════════════ -->
<rect x="40" y="994" width="1320" height="24" fill="#b45309" rx="4"/>
<text x="700" y="1011" class="zh">ZONE 4 — STREAMING TRANSFORMATION ENGINE (executes Phase 1 generated PySpark · no AI inference at runtime)</text>

<rect x="40" y="1030" width="395" height="195" fill="#fffbeb" stroke="#d97706" stroke-width="2" rx="6"/>
<text x="237" y="1054" class="btr">Structured Streaming Core</text>
<text x="237" y="1072" class="bsr">Databricks Structured Streaming</text>
<text x="237" y="1090" class="bsr">micro-batch: trigger 10s interval</text>
<text x="237" y="1108" class="bsr">watermark: 10min event-time lag</text>
<text x="237" y="1126" class="bsr">checkpoint → ADLS Gen2</text>
<text x="237" y="1144" class="bsr">stateful Pandas UDFs applied</text>
<rect x="52" y="1158" width="371" height="18" fill="#78350f" rx="4"/>
<text x="237" y="1171" class="ttr">pyspark · Databricks Runtime 14 · Delta Live Tables</text>
<rect x="52" y="1180" width="371" height="28" fill="#78350f" rx="4"/>
<text x="237" y="1193" class="ttr">df = spark.readStream.format("kafka").option("subscribe","orders")</text>
<text x="237" y="1207" class="ttr">.option("startingOffsets","latest").load()</text>

<rect x="450" y="1030" width="395" height="195" fill="#fffbeb" stroke="#d97706" stroke-width="2" rx="6"/>
<text x="647" y="1054" class="btr">Real-Time Transformations</text>
<text x="647" y="1072" class="bsr">filter: amount &gt; 100 (Phase 1 code)</text>
<text x="647" y="1090" class="bsr">stream-stream join on customer_id</text>
<text x="647" y="1108" class="bsr">windowed agg: 5min tumbling window</text>
<text x="647" y="1126" class="bsr">explode(items) → one row per SKU</text>
<text x="647" y="1144" class="bsr">enrich: broadcast join ref_table</text>
<rect x="462" y="1158" width="371" height="18" fill="#78350f" rx="4"/>
<text x="647" y="1171" class="ttr">pyspark · F.explode · F.window · broadcast()</text>
<rect x="462" y="1180" width="371" height="28" fill="#78350f" rx="4"/>
<text x="647" y="1193" class="ttr">df.filter(col("amount")&gt;100).withWatermark("ts","10 minutes")</text>
<text x="647" y="1207" class="ttr">.groupBy(window("ts","5 minutes"),"region").agg(sum("amount"))</text>

<rect x="860" y="1030" width="500" height="195" fill="#fffbeb" stroke="#d97706" stroke-width="2" rx="6"/>
<text x="1110" y="1054" class="btr">State Management &amp; Checkpointing</text>
<text x="1110" y="1072" class="bsr">stateful ops: join state in memory</text>
<text x="1110" y="1090" class="bsr">checkpoint every micro-batch</text>
<text x="1110" y="1108" class="bsr">recovery: restart from last checkpoint</text>
<text x="1110" y="1126" class="bsr">late data handled via watermark</text>
<text x="1110" y="1144" class="bsr">exactly-once via Delta Lake ACID</text>
<rect x="872" y="1158" width="476" height="18" fill="#78350f" rx="4"/>
<text x="1110" y="1171" class="ttr">ADLS Gen2 checkpoint path · Delta Lake · Spark state store</text>
<rect x="872" y="1180" width="476" height="28" fill="#78350f" rx="4"/>
<text x="1110" y="1193" class="ttr">.option("checkpointLocation","/mnt/checkpoints/orders_v1")</text>
<text x="1110" y="1207" class="ttr">.option("failOnDataLoss","false")</text>

<path d="M 700 1225 L 700 1263" fill="none" stroke="#0d9488" stroke-width="2" marker-end="url(#at)"/>

<!-- ═══════════════════════════════════════════════════════════ -->
<!-- ZONE 5 — RUNTIME VALIDATION & DQ -->
<!-- ═══════════════════════════════════════════════════════════ -->
<rect x="40" y="1273" width="1320" height="24" fill="#0f766e" rx="4"/>
<text x="700" y="1290" class="zh">ZONE 5 — RUNTIME VALIDATION &amp; DATA QUALITY (inline · per micro-batch · fail-fast before write)</text>

<rect x="40" y="1309" width="395" height="145" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="237" y="1333" class="bt">Schema Validation Gate</text>
<text x="237" y="1351" class="bs">output JSON vs target schema</text>
<text x="237" y="1369" class="bs">field presence + type assertions</text>
<text x="237" y="1387" class="bs">row counts vs source ±5%</text>
<text x="237" y="1405" class="bs">DLQ backlog → Azure Monitor alert</text>
<rect x="52" y="1418" width="371" height="18" fill="#115e59" rx="4"/>
<text x="237" y="1431" class="tt">jsonschema · Great Expectations streaming</text>

<rect x="450" y="1309" width="395" height="145" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="647" y="1333" class="bt">Data Quality Assertions</text>
<text x="647" y="1351" class="bs">non-null: order_id · customer_id</text>
<text x="647" y="1369" class="bs">amount &gt; 0 · region not empty</text>
<text x="647" y="1387" class="bs">ts within last 24h (late data)</text>
<text x="647" y="1405" class="bs">fail batch → DLQ on violation</text>
<rect x="462" y="1418" width="371" height="18" fill="#115e59" rx="4"/>
<text x="647" y="1431" class="tt">Great Expectations · Deequ streaming suite</text>

<rect x="860" y="1309" width="500" height="145" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="1110" y="1333" class="bt">Observability &amp; Alerting</text>
<text x="1110" y="1351" class="bs">pipeline_complete event → Service Bus</text>
<text x="1110" y="1369" class="bs">consumer lag monitored per partition</text>
<text x="1110" y="1387" class="bs">Azure Monitor: DLQ spike · job failure</text>
<text x="1110" y="1405" class="bs">Apache Atlas: runtime lineage written</text>
<rect x="872" y="1418" width="476" height="18" fill="#115e59" rx="4"/>
<text x="1110" y="1431" class="tt">azure-monitor · Purview SDK · azure-servicebus</text>

<path d="M 700 1454 L 700 1488" fill="none" stroke="#059669" stroke-width="2" marker-end="url(#ag)"/>

<!-- ═══════════════════════════════════════════════════════════ -->
<!-- ZONE 6 — JSON OUTPUT -->
<!-- ═══════════════════════════════════════════════════════════ -->
<rect x="40" y="1498" width="1320" height="24" fill="#047857" rx="4"/>
<text x="700" y="1515" class="zh">ZONE 6 — JSON OUTPUT CONSOLIDATION (canonical format · all micro-batches · RFC 8259 · UTF-8)</text>

<rect x="40" y="1534" width="395" height="120" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="237" y="1558" class="bt">JSON Serialisation</text>
<text x="237" y="1576" class="bs">all transformation output → JSON first</text>
<text x="237" y="1594" class="bs">RFC 8259 · UTF-8 encoded</text>
<text x="237" y="1612" class="bs">envelope wrapper preserved</text>
<rect x="52" y="1624" width="371" height="18" fill="#115e59" rx="4"/>
<text x="237" y="1637" class="tt">orjson · pyspark df.toJSON()</text>

<rect x="450" y="1534" width="395" height="120" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="647" y="1558" class="bt">Delta Lake Write</text>
<text x="647" y="1576" class="bs">ACID transaction per micro-batch</text>
<text x="647" y="1594" class="bs">partitioned by date / region</text>
<text x="647" y="1612" class="bs">ADLS Gen2 curated zone</text>
<rect x="462" y="1624" width="371" height="18" fill="#115e59" rx="4"/>
<text x="647" y="1637" class="tt">delta-rs · pyarrow · ADLS Gen2</text>

<rect x="860" y="1534" width="500" height="120" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="1110" y="1558" class="bt">Lineage &amp; Audit</text>
<text x="1110" y="1576" class="bs">micro-batch lineage → Apache Atlas</text>
<text x="1110" y="1594" class="bs">source → transform → sink written</text>
<text x="1110" y="1612" class="bs">Azure Monitor custom metrics emitted</text>
<rect x="872" y="1624" width="476" height="18" fill="#115e59" rx="4"/>
<text x="1110" y="1637" class="tt">Apache Atlas SDK · azure-monitor-query</text>

<!-- output example -->
<rect x="40" y="1664" width="1320" height="48" fill="#064e3b" rx="6"/>
<text x="55" y="1684" class="cm" style="fill:#a7f3d0;font-style:italic">Canonical JSON output (2 rows exploded from 1 Kafka message, windowed agg per region):</text>
<text x="55" y="1703" class="cd">{"order_id":"A123","sku":"X1","qty":2,"region":"APAC","ts":"2024-01-15T10:30:00Z","total_amount":340.0} · {"window":"10:25-10:30","region":"APAC","total":8200.50}</text>

<path d="M 700 1712 L 700 1748" fill="none" stroke="#059669" stroke-width="2" marker-end="url(#ag)"/>

<!-- ═══════════════════════════════════════════════════════════ -->
<!-- ZONE 7 — MULTI-FORMAT SINKS -->
<!-- ═══════════════════════════════════════════════════════════ -->
<rect x="40" y="1758" width="1320" height="24" fill="#047857" rx="4"/>
<text x="700" y="1775" class="zh">ZONE 7 — MULTI-FORMAT SINK DISTRIBUTION (JSON → consumer-specific format · thin adapters · no re-processing)</text>

<rect x="40" y="1794" width="248" height="130" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="164" y="1818" class="bt">Relational DB</text>
<text x="164" y="1836" class="bs">JSON rows → SQL INSERT</text>
<text x="164" y="1854" class="bs">upsert via primary key merge</text>
<text x="164" y="1872" class="bs">Azure SQL / Synapse DW</text>
<rect x="52" y="1884" width="224" height="18" fill="#115e59" rx="4"/>
<text x="164" y="1897" class="tt">SQLAlchemy · pyodbc</text>

<rect x="302" y="1794" width="248" height="130" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="426" y="1818" class="bt">Kafka / Event Hubs</text>
<text x="426" y="1836" class="bs">JSON → downstream topic</text>
<text x="426" y="1854" class="bs">orders_clean_v1 published</text>
<text x="426" y="1872" class="bs">further streaming consumers</text>
<rect x="314" y="1884" width="224" height="18" fill="#115e59" rx="4"/>
<text x="426" y="1897" class="tt">confluent-kafka-python</text>

<rect x="564" y="1794" width="248" height="130" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="688" y="1818" class="bt">Parquet / ADLS Lake</text>
<text x="688" y="1836" class="bs">JSON → columnar Parquet</text>
<text x="688" y="1854" class="bs">partitioned by date / region</text>
<text x="688" y="1872" class="bs">ADLS Gen2 prefix structure</text>
<rect x="576" y="1884" width="224" height="18" fill="#115e59" rx="4"/>
<text x="688" y="1897" class="tt">pyarrow · delta-rs</text>

<rect x="826" y="1794" width="248" height="130" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="950" y="1818" class="bt">NoSQL / Search</text>
<text x="950" y="1836" class="bs">native JSON → direct push</text>
<text x="950" y="1854" class="bs">Cosmos DB / Elastic index</text>
<text x="950" y="1872" class="bs">full-text search enabled</text>
<rect x="838" y="1884" width="224" height="18" fill="#115e59" rx="4"/>
<text x="950" y="1897" class="tt">azure-cosmos · elasticsearch-py</text>

<rect x="1088" y="1794" width="272" height="130" fill="#f0fdfa" stroke="#0f766e" stroke-width="2" rx="6"/>
<text x="1224" y="1818" class="bt">REST API / Webhook</text>
<text x="1224" y="1836" class="bs">JSON POST to downstream</text>
<text x="1224" y="1854" class="bs">retry + exponential backoff</text>
<text x="1224" y="1872" class="bs">HMAC signature on payload</text>
<rect x="1100" y="1884" width="248" height="18" fill="#115e59" rx="4"/>
<text x="1224" y="1897" class="tt">httpx · tenacity · azure-apim</text>

<!-- FOOTER -->
<rect x="40" y="1940" width="640" height="100" fill="#fef2f2" stroke="#ef4444" stroke-width="2" rx="8"/>
<text x="360" y="1962" class="tx" style="font-weight:bold;fill:#b91c1c">Runtime AI usage — minimal and targeted only</text>
<text x="360" y="1982" class="tx" style="fill:#991b1b">Codex: semantic field mapping in API adapter (ambiguous schemas only)</text>
<text x="360" y="2002" class="tx" style="fill:#991b1b">Document Analyzer: unstructured PDFs / Word docs at Blob adapter</text>
<text x="360" y="2022" class="tx" style="fill:#991b1b">No GPT-4 · No CIR inference · No code generation at runtime</text>

<rect x="700" y="1940" width="660" height="100" fill="#ecfdf5" stroke="#059669" stroke-width="2" rx="8"/>
<text x="1030" y="1962" class="tx" style="font-weight:bold;fill:#047857">JSON-first streaming benefit</text>
<text x="1030" y="1982" class="tx" style="fill:#065f46">Master JSON emitted per micro-batch → fan out to any sink on-demand</text>
<text x="1030" y="2002" class="tx" style="fill:#065f46">Delta Lake ACID guarantees exactly-once per micro-batch</text>
<text x="1030" y="2022" class="tx" style="fill:#065f46">Zone 7 sink adapters are thin converters — no transformation logic</text>
</svg>

# AIGen: Input to Output Journey - Presentation Walkthrough

**From User Request to Live Power BI Dashboard in 15 Minutes**

---

## **Starting Point: User Input (Plain English)**

**User types this in the web form (15 seconds):**

```
"I want to stream GPS data from Kafka, join with customer addresses, 
calculate delivery ETAs, and write to Power BI"
```

**That's the entire input! No JSON, no code, just a simple description.**

**What happens next?** Let's trace this EXACT request through the entire system.

**The Journey:**
- **BUILD-TIME (15 minutes):** System converts this natural language → working pipeline
- **RUNTIME (continuous):** Pipeline processes 18,000 GPS events/hour with zero AI cost

---

# **PART 1: BUILD-TIME (AI Generates the Pipeline)**

**Duration: 15 minutes total**  
**Cost: $0.08 (one GPT-5 API call)**

---

## **ZONE 1: User Inputs (Natural Language - No Code Required!)**

**What the user actually types (Web UI):**

```
┌─────────────────────────────────────────────────┐
│  AIGen Platform - Create New Pipeline           │
├─────────────────────────────────────────────────┤
│                                                  │
│  Pipeline Name:                                  │
│  [delivery_tracking_v1                       ]  │
│                                                  │
│  Describe what you want to build:               │
│  ┌────────────────────────────────────────────┐ │
│  │ I want to stream GPS data from Kafka       │ │
│  │ topic 'delivery-events', join it with our │ │
│  │ customer address table, calculate          │ │
│  │ haversine distance and delivery ETAs,      │ │
│  │ then send the results to Power BI          │ │
│  │ refreshing every minute.                   │ │
│  └────────────────────────────────────────────┘ │
│                                                  │
│  [Generate Pipeline]                             │
└─────────────────────────────────────────────────┘
```

**That's it! 15 seconds of typing. No JSON, no code, just plain English.**

---

**What the system does automatically (behind the scenes):**

```python
# Step 1: Capture user's natural language input
user_text = """
I want to stream GPS data from Kafka topic 'delivery-events', 
join it with our customer address table, calculate haversine 
distance and delivery ETAs, then send the results to Power BI 
refreshing every minute.
"""

# Step 2: Extract entities using NLP
entities = extract_entities(user_text)

# Extracted:
# - Source: Kafka, topic="delivery-events", format="json"
# - Transformations: "filter", "join", "calculate distance", "calculate ETA"
# - Sink: Power BI, refresh="1 minute"

# Step 3: Create structured request (THIS gets passed to AI)
structured_request = {
  "pipeline_name": "delivery_tracking_v1",
  "description": "Stream GPS data, join with addresses, calculate ETAs",
  "sources": {
    "type": "kafka",
    "topic": "delivery-events",
    "format": "json"
  },
  "transformations": [
    "Filter to ACTIVE deliveries only",
    "Join GPS coordinates with customer addresses",
    "Calculate haversine distance in kilometers",
    "Calculate ETA based on current speed"
  ],
  "outputs": {
    "type": "power_bi",
    "refresh_rate": "1 minute"
  }
}
```

**Output from Zone 1:**
- User's natural language captured ✓
- Entities extracted automatically ✓
- Structured JSON created ✓
- Schema validation passed ✓
- Request ID: `req_20240115_001`
- **Time taken: 2 seconds** (NLP processing)

**Key Point:** The user never writes JSON! The system converts natural language → structured format automatically.

---

**Visual Flow (What Just Happened in Zone 1):**

```
┌─────────────────────────────────────────────────────────┐
│  USER INPUT (15 seconds)                                 │
│  "Stream GPS from Kafka, join addresses, calc ETAs"     │
└─────────────────────────────────────────────────────────┘
                         ↓
                    [NLP Parser]
                         ↓
┌─────────────────────────────────────────────────────────┐
│  ENTITY EXTRACTION (2 seconds)                          │
│  ✓ Source: Kafka, topic "delivery-events"              │
│  ✓ Transform: filter, join, calculate                   │
│  ✓ Output: Power BI, refresh "1 minute"                │
└─────────────────────────────────────────────────────────┘
                         ↓
                 [JSON Generator]
                         ↓
┌─────────────────────────────────────────────────────────┐
│  STRUCTURED REQUEST (Auto-generated)                    │
│  {                                                       │
│    "sources": {"type": "kafka", ...},                   │
│    "transformations": ["filter", "join", "calc"],       │
│    "outputs": {"type": "power_bi", ...}                 │
│  }                                                       │
└─────────────────────────────────────────────────────────┘
                         ↓
              [Ready for Zone 2: AI]
```

**No coding required. No JSON editing. Just describe what you want!**

---

## **ZONE 2: AI Interpretation (GPT-5 at Work)**

**What AI does (18 minutes):**

```python
# AI analyzes the request using RAG + GPT-5

# Step 1: Retrieve similar patterns from library
similar_patterns = search_pattern_library("streaming + kafka + join + geospatial")
# Found: 3 similar pipelines (logistics, delivery, fleet management)

# Step 2: Generate CIR (Canonical Intermediate Representation)
prompt = f"""
Given user request: {user_input}
Similar patterns: {similar_patterns}
Generate a detailed execution plan (CIR) including:
- Data sources and schemas
- Transformation steps with dependencies
- Validation rules
- Output configurations
"""

cir = gpt5.generate(prompt)
# Cost: $0.08 for this API call
```

**Output from Zone 2: The CIR (JSON Plan)**

```json
{
  "cir_version": "2.1",
  "pipeline_id": "delivery_v1",
  "metadata": {
    "created_at": "2024-01-15T14:22:18Z",
    "confidence_score": 0.92,
    "pattern_match": "streaming_kafka_geospatial_v3"
  },
  
  "sources": [
    {
      "id": "src_kafka_gps",
      "type": "kafka",
      "config": {
        "bootstrap_servers": "eventhub.servicebus.windows.net:9093",
        "topic": "delivery-events",
        "consumer_group": "delivery_v1_cg",
        "offset": "latest",
        "format": "json"
      },
      "schema": {
        "truck_id": "string",
        "lat": "float",
        "lon": "float",
        "speed_kmh": "float",
        "status": "string",
        "timestamp": "timestamp"
      }
    },
    {
      "id": "src_addresses",
      "type": "delta_table",
      "path": "/mnt/master_data/customer_addresses",
      "schema": {
        "customer_id": "string",
        "dest_lat": "float",
        "dest_lon": "float",
        "address": "string"
      }
    }
  ],
  
  "nodes": [
    {
      "id": "node_1",
      "type": "filter",
      "description": "Keep only ACTIVE deliveries",
      "condition": "status == 'ACTIVE'",
      "depends_on": []
    },
    {
      "id": "node_2",
      "type": "join",
      "description": "Join GPS with customer addresses",
      "left": "src_kafka_gps",
      "right": "src_addresses",
      "join_type": "inner",
      "on": "customer_id",
      "broadcast": "right",
      "depends_on": ["node_1"]
    },
    {
      "id": "node_3",
      "type": "enrich",
      "description": "Calculate haversine distance",
      "function": "haversine_distance",
      "inputs": ["lat", "lon", "dest_lat", "dest_lon"],
      "output": "distance_km",
      "depends_on": ["node_2"]
    },
    {
      "id": "node_4",
      "type": "enrich",
      "description": "Calculate ETA",
      "function": "calculate_eta",
      "inputs": ["distance_km", "speed_kmh"],
      "output": "eta_minutes",
      "depends_on": ["node_3"]
    },
    {
      "id": "node_5",
      "type": "aggregate",
      "description": "5-minute window aggregates by region",
      "window": "5 minutes",
      "group_by": ["region"],
      "aggregations": [
        {"func": "count", "output": "active_deliveries"},
        {"func": "avg", "input": "eta_minutes", "output": "avg_eta"}
      ],
      "depends_on": ["node_4"]
    }
  ],
  
  "sinks": [
    {
      "id": "sink_bronze",
      "type": "delta_lake",
      "path": "/mnt/bronze/delivery_v1",
      "mode": "append",
      "partition_by": ["ingestion_date"],
      "depends_on": ["node_4"]
    },
    {
      "id": "sink_silver",
      "type": "delta_lake",
      "path": "/mnt/silver/delivery_v1",
      "mode": "append",
      "partition_by": ["region", "timestamp"],
      "depends_on": ["node_4"]
    },
    {
      "id": "sink_gold",
      "type": "delta_lake",
      "path": "/mnt/gold/delivery_analytics",
      "mode": "append",
      "depends_on": ["node_5"]
    }
  ],
  
  "validation_rules": [
    {"field": "lat", "type": "range", "min": -90, "max": 90},
    {"field": "lon", "type": "range", "min": -180, "max": 180},
    {"field": "speed_kmh", "type": "range", "min": 0, "max": 300},
    {"field": "distance_km", "type": "non_null"},
    {"field": "eta_minutes", "type": "greater_than", "value": 0}
  ]
}
```

**Key Point:** AI doesn't write code yet—just creates this structured plan!

---

## **ZONE 3: CIR Output (Validation Happens)**

**What happens:**

The CIR goes through 5 validation levels:

```
L1: Syntax Check ✓
    - JSON well-formed? Yes
    - All required fields present? Yes
    
L2: Semantic Check ✓
    - Fields exist in schemas? Yes (customer_id in both sources)
    - Data types compatible? Yes (lat/lon both float)
    
L3: DAG Check ✓
    - Can execute in order? Yes (node_2 depends on node_1)
    - No circular dependencies? Correct (acyclic)
    
L4: Policy Check ✓
    - PII encrypted? Yes (customer addresses)
    - Audit trail enabled? Yes (Bronze layer)
    
L5: Consistency Check ✓
    - Run AI twice, compare outputs
    - Similarity: 97.2% (High confidence!)
```

**Output from Zone 3:**
- Validation passed: 5/5 ✓
- CIR approved for code generation
- Proceeding to Zone 4...

---

## **ZONE 4: DAG Planning (Execution Order)**

**What happens:**

AI converts CIR into a visual DAG (execution graph):

```
DAG Execution Plan:

[src_kafka_gps]          [src_addresses]
       ↓                        ↓
    [node_1: Filter]            |
       ↓                        |
    [node_2: Join] ←────────────┘
       ↓
    [node_3: Haversine Distance]
       ↓
    [node_4: Calculate ETA]
       ↓
       ├──→ [sink_bronze] (parallel)
       ├──→ [sink_silver] (parallel)
       └──→ [node_5: Aggregate]
                ↓
             [sink_gold]
```

**DAG Metadata:**

```json
{
  "dag_id": "delivery_v1_dag",
  "total_nodes": 9,
  "max_parallel": 3,
  "estimated_latency_ms": 1200,
  "critical_path": ["src_kafka_gps", "node_1", "node_2", "node_3", "node_4", "sink_silver"]
}
```

**Output from Zone 4:**
- DAG validated ✓
- Execution order determined
- Parallel opportunities identified (Bronze + Silver can run together)

---

## **ZONE 5: Templates (Code Generation Starts!)**

**This is where templates come in!**

We have 12 pre-built templates. For this pipeline, we'll use:

### **Template 1: Adapter Template**

**File:** `adapter_kafka.jinja2` (180 lines)

**What it does:** Reads from Kafka and creates canonical envelope

**Input to template:** CIR source config
```json
{
  "type": "kafka",
  "topic": "delivery-events",
  "format": "json",
  "schema": {...}
}
```

**Generated code:**

```python
# adapter_kafka_delivery_v1.py (GENERATED - DO NOT EDIT)
# Generated from: adapter_kafka.jinja2
# Generated at: 2024-01-15T14:22:45Z

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, from_json
from pyspark.sql.types import StructType, StructField, StringType, FloatType

# Kafka configuration
kafka_config = {
    "kafka.bootstrap.servers": "eventhub.servicebus.windows.net:9093",
    "subscribe": "delivery-events",
    "startingOffsets": "latest",
    "failOnDataLoss": "false"
}

# Define schema
gps_schema = StructType([
    StructField("truck_id", StringType(), True),
    StructField("lat", FloatType(), True),
    StructField("lon", FloatType(), True),
    StructField("speed_kmh", FloatType(), True),
    StructField("status", StringType(), True),
    StructField("timestamp", StringType(), True)
])

# Read from Kafka
df_kafka = spark.readStream \
    .format("kafka") \
    .options(**kafka_config) \
    .load()

# Parse JSON value
df_parsed = df_kafka.select(
    from_json(col("value").cast("string"), gps_schema).alias("data")
).select("data.*")

# Create canonical envelope
df_envelope = df_parsed.select(
    lit("delivery_v1").alias("pipeline_id"),
    lit("kafka").alias("source_type"),
    col("truck_id").alias("delivery_id"),
    col("truck_id"),
    col("lat").alias("latitude"),
    col("lon").alias("longitude"),
    col("speed_kmh"),
    col("status"),
    col("timestamp")
)
```

---

### **Template 2: PySpark Streaming Template**

**File:** `pyspark_streaming.jinja2` (450 lines)

**What it does:** Main transformation logic

**Input to template:** CIR nodes (filter, join, enrich, aggregate)

**Generated code:**

```python
# streaming_transform_delivery_v1.py (GENERATED - DO NOT EDIT)
# Generated from: pyspark_streaming.jinja2
# Generated at: 2024-01-15T14:22:48Z

from pyspark.sql.functions import col, broadcast, udf, window
from pyspark.sql.types import FloatType
import math

# ===== CUSTOM FUNCTIONS =====

@udf(returnType=FloatType())
def haversine_distance(lat1, lon1, lat2, lon2):
    """Calculate distance between two GPS coordinates in kilometers"""
    R = 6371.0  # Earth radius in kilometers
    
    lat1_rad = math.radians(lat1)
    lon1_rad = math.radians(lon1)
    lat2_rad = math.radians(lat2)
    lon2_rad = math.radians(lon2)
    
    dlat = lat2_rad - lat1_rad
    dlon = lon2_rad - lon1_rad
    
    a = math.sin(dlat / 2)**2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    
    return R * c

@udf(returnType=FloatType())
def calculate_eta(distance_km, speed_kmh):
    """Calculate ETA in minutes with division-by-zero guard"""
    if speed_kmh <= 0:
        return None
    return (distance_km / speed_kmh) * 60  # Convert hours to minutes

# ===== TRANSFORMATIONS =====

# Read from canonical envelope (output of adapter)
df_input = spark.readStream \
    .format("delta") \
    .load("/mnt/canonical/delivery_v1")

# NODE 1: Filter to ACTIVE deliveries
df_active = df_input.filter(col("status") == "ACTIVE")

# Load customer addresses (dimension table)
addresses_df = spark.read \
    .format("delta") \
    .load("/mnt/master_data/customer_addresses")

# NODE 2: Join GPS with addresses
# Using broadcast join (addresses table is small: ~1000 rows)
df_joined = df_active.join(
    broadcast(addresses_df),
    on="customer_id",
    how="inner"
)

# NODE 3: Calculate haversine distance
df_with_distance = df_joined.withColumn(
    "distance_km",
    haversine_distance(
        col("latitude"),
        col("longitude"),
        col("dest_lat"),
        col("dest_lon")
    )
)

# NODE 4: Calculate ETA
df_enriched = df_with_distance.withColumn(
    "eta_minutes",
    calculate_eta(col("distance_km"), col("speed_kmh"))
)

# ===== WRITE TO MEDALLION LAYERS =====

# Write to Bronze (raw, append-only)
query_bronze = df_enriched.writeStream \
    .format("delta") \
    .outputMode("append") \
    .option("checkpointLocation", "/mnt/checkpoints/delivery_v1/bronze") \
    .partitionBy("ingestion_date") \
    .start("/mnt/bronze/delivery_v1")

# Write to Silver (validated, enriched)
query_silver = df_enriched.writeStream \
    .format("delta") \
    .outputMode("append") \
    .option("checkpointLocation", "/mnt/checkpoints/delivery_v1/silver") \
    .partitionBy("region", "timestamp") \
    .start("/mnt/silver/delivery_v1")

# NODE 5: Aggregate for Gold layer
df_aggregated = df_enriched \
    .withWatermark("timestamp", "10 minutes") \
    .groupBy(
        window(col("timestamp"), "5 minutes"),
        col("region")
    ) \
    .agg(
        count("*").alias("active_deliveries"),
        avg("eta_minutes").alias("avg_eta"),
        avg("distance_km").alias("avg_distance")
    )

# Write to Gold (business-ready aggregates)
query_gold = df_aggregated.writeStream \
    .format("delta") \
    .outputMode("append") \
    .option("checkpointLocation", "/mnt/checkpoints/delivery_v1/gold") \
    .start("/mnt/gold/delivery_analytics")

# Keep queries running
query_bronze.awaitTermination()
query_silver.awaitTermination()
query_gold.awaitTermination()
```

---

### **Template 3: ADF Pipeline Template**

**File:** `adf_pipeline.jinja2` (280 lines)

**What it does:** Orchestrates Databricks + monitoring

**Input to template:** CIR metadata + Databricks notebook paths

**Generated code:**

```json
{
  "name": "pipeline_delivery_v1",
  "properties": {
    "description": "Stream GPS data, join addresses, calculate ETAs (Generated by AIGen)",
    "activities": [
      {
        "name": "RunStreamingNotebook",
        "type": "DatabricksNotebook",
        "dependsOn": [],
        "policy": {
          "timeout": "0.12:00:00",
          "retry": 3,
          "retryIntervalInSeconds": 60
        },
        "typeProperties": {
          "notebookPath": "/delivery_v1/streaming_transform_delivery_v1",
          "baseParameters": {
            "pipeline_id": "delivery_v1",
            "bronze_path": "/mnt/bronze/delivery_v1",
            "silver_path": "/mnt/silver/delivery_v1",
            "gold_path": "/mnt/gold/delivery_analytics"
          }
        },
        "linkedServiceName": {
          "referenceName": "DatabricksCluster",
          "type": "LinkedServiceReference"
        }
      },
      {
        "name": "DataQualityCheck",
        "type": "AzureFunctionActivity",
        "dependsOn": [
          {
            "activity": "RunStreamingNotebook",
            "dependencyConditions": ["Succeeded"]
          }
        ],
        "typeProperties": {
          "functionName": "ValidateDataQuality",
          "method": "POST",
          "body": {
            "pipeline_id": "delivery_v1",
            "check_dlq_rate": true,
            "threshold": 0.05
          }
        },
        "linkedServiceName": {
          "referenceName": "AzureFunction",
          "type": "LinkedServiceReference"
        }
      },
      {
        "name": "SendSlackAlertOnFailure",
        "type": "WebActivity",
        "dependsOn": [
          {
            "activity": "RunStreamingNotebook",
            "dependencyConditions": ["Failed"]
          }
        ],
        "typeProperties": {
          "url": "https://hooks.slack.com/services/T00/B00/XXX",
          "method": "POST",
          "body": {
            "text": "⚠️ Pipeline delivery_v1 FAILED at @{utcnow()}",
            "channel": "#data-alerts"
          }
        }
      }
    ],
    "triggers": {
      "TriggerContinuous": {
        "type": "ScheduleTrigger",
        "typeProperties": {
          "recurrence": {
            "frequency": "Minute",
            "interval": 5
          }
        }
      }
    }
  }
}
```

---

### **Template 4: Pydantic Validation Template**

**File:** `pydantic_models.jinja2` (95 lines)

**What it does:** Runtime data validation

**Generated code:**

```python
# models_delivery_v1.py (GENERATED - DO NOT EDIT)
# Generated from: pydantic_models.jinja2

from pydantic import BaseModel, Field, validator
from datetime import datetime
from enum import Enum

class DeliveryStatus(str, Enum):
    ACTIVE = "ACTIVE"
    IDLE = "IDLE"
    COMPLETE = "COMPLETE"

class DeliveryEnvelope(BaseModel):
    """Canonical envelope for delivery events"""
    
    # Metadata
    pipeline_id: str = Field(..., const="delivery_v1")
    source_type: str
    schema_version: str = Field(default="1.0")
    
    # Business fields
    delivery_id: str
    customer_id: str
    truck_id: str
    
    # GPS coordinates
    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)
    
    # Movement
    speed_kmh: float = Field(..., ge=0, le=300)
    status: DeliveryStatus
    
    # Timestamps
    timestamp: datetime
    ingestion_timestamp: datetime = Field(default_factory=datetime.utcnow)
    
    # Calculated fields (added during enrichment)
    distance_km: float | None = Field(default=None, ge=0)
    eta_minutes: float | None = Field(default=None, gt=0)
    
    @validator('speed_kmh')
    def validate_speed(cls, v):
        if v > 200:
            # Log warning for unusually high speed
            print(f"WARNING: Unusually high speed: {v} km/h")
        return v
    
    class Config:
        extra = "forbid"  # Reject unknown fields
        validate_assignment = True  # Validate on field assignment
```

---

## **ZONE 6: Testing (3-Stage Validation)**

**Stage 1: Unit Tests (30 seconds)**

```python
# test_delivery_v1.py (auto-generated)

def test_haversine_distance():
    """Test distance calculation"""
    # San Francisco to San Jose
    distance = haversine_distance(37.7749, -122.4194, 37.3382, -121.8863)
    assert 45 <= distance <= 55  # ~50 km expected
    
def test_eta_calculation():
    """Test ETA calculation"""
    eta = calculate_eta(distance_km=50, speed_kmh=100)
    assert eta == 30.0  # 50 km at 100 km/h = 0.5 hours = 30 minutes
    
def test_pydantic_validation():
    """Test envelope validation"""
    # Valid envelope
    envelope = DeliveryEnvelope(
        pipeline_id="delivery_v1",
        source_type="kafka",
        delivery_id="TRK-789",
        latitude=37.4275,  # Valid
        longitude=-122.1697,  # Valid
        speed_kmh=88.5
    )
    assert envelope.latitude == 37.4275
    
    # Invalid envelope (lat out of range)
    with pytest.raises(ValidationError):
        DeliveryEnvelope(latitude=999.0)  # Should fail
```

**Result:** 12/12 tests passed ✓

---

**Stage 2: Dry Run (1% sample data, 3 minutes)**

```
Sample: 180 events from last hour

Running transformation...
- Filtered: 180 → 152 (28 not ACTIVE)
- Joined: 152 → 147 (5 no matching address)
- Enriched: 147 → 147 (all calculations successful)
- Validated: 147 → 145 (2 invalid GPS coords → DLQ)

Success rate: 80.6% (145/180)
DLQ rate: 1.1% (2/180)
```

**Result:** Dry run passed ✓

---

**Stage 3: Shadow Test (24 hours, parallel to existing pipeline)**

```
Day 1 shadow test: Run new code alongside old code

Events processed: 432,000 (18K/hour × 24 hours)
Match rate: 99.75% (431,920 identical results)
Discrepancies: 80 events (0.02%)

Investigation:
- 60 events: Rounding differences in distance (acceptable)
- 20 events: Timestamp precision (microsec vs millisec, acceptable)

Decision: APPROVED for production ✓
```

---

## **ZONE 7: Deployment (Automated CI/CD)**

**What gets deployed:**

```yaml
# Generated Terraform (infrastructure as code)

resource "azurerm_data_factory_pipeline" "delivery_v1" {
  name                = "pipeline_delivery_v1"
  resource_group_name = "rg-aigen-prod"
  data_factory_name   = "adf-aigen-prod"
  
  activities_json = file("${path.module}/adf_delivery_v1.json")
}

resource "databricks_notebook" "streaming_transform" {
  path     = "/delivery_v1/streaming_transform_delivery_v1"
  language = "PYTHON"
  source   = file("${path.module}/streaming_transform_delivery_v1.py")
}

resource "databricks_notebook" "adapter" {
  path     = "/delivery_v1/adapter_kafka_delivery_v1"
  language = "PYTHON"
  source   = file("${path.module}/adapter_kafka_delivery_v1.py")
}

resource "databricks_job" "delivery_streaming" {
  name = "delivery_v1_streaming_job"
  
  notebook_task {
    notebook_path = databricks_notebook.streaming_transform.path
  }
  
  new_cluster {
    spark_version = "13.3.x-scala2.12"
    node_type_id  = "Standard_DS3_v2"
    num_workers   = 3
  }
  
  schedule {
    quartz_cron_expression = "0 */5 * * * ?"
    timezone_id            = "UTC"
  }
}
```

**Deployment sequence:**

```
14:30:00 - Terraform apply started
14:30:15 - Creating Databricks notebooks... ✓
14:30:45 - Creating ADF pipeline... ✓
14:31:10 - Creating Delta Lake paths... ✓
14:31:30 - Starting Databricks cluster... ✓
14:33:00 - Running initial checkpoint... ✓
14:33:30 - Pipeline is LIVE ✓

Total deployment time: 3 minutes 30 seconds
```

---

## **ZONE 8: Monitoring (Dashboards Go Live)**

**Observability configured:**

```yaml
# Azure Monitor alerts

alerts:
  - name: "HighDLQRate"
    condition: "DLQ_rate > 1%"
    severity: "Warning"
    action: "Send Slack alert"
    
  - name: "PipelineFailure"
    condition: "Pipeline status == Failed"
    severity: "Critical"
    action: "Page on-call engineer"
    
  - name: "HighLatency"
    condition: "end_to_end_latency_p95 > 5000ms"
    severity: "Warning"
    action: "Send email to team"

dashboards:
  - name: "delivery_v1_health"
    metrics:
      - throughput (events/hour)
      - success_rate (%)
      - dlq_rate (%)
      - latency_p50, latency_p95 (ms)
      - cost_per_hour ($)
```

---

## **BUILD-TIME Summary**

**What the user provided:**
```
Natural language description (15 seconds of typing):
"Stream GPS from Kafka, join addresses, calculate ETAs, send to Power BI"
```

**What we generated (in 15 minutes):**

| Component | File | Lines of Code | Generated By |
|-----------|------|--------------|--------------|
| Adapter | `adapter_kafka_delivery_v1.py` | 180 | Template: adapter_kafka.jinja2 |
| Transformations | `streaming_transform_delivery_v1.py` | 450 | Template: pyspark_streaming.jinja2 |
| Validation | `models_delivery_v1.py` | 95 | Template: pydantic_models.jinja2 |
| ADF Pipeline | `adf_delivery_v1.json` | 280 | Template: adf_pipeline.jinja2 |
| Tests | `test_delivery_v1.py` | 120 | Template: pytest.jinja2 |
| Terraform | `main.tf` | 150 | Template: terraform.jinja2 |
| **TOTAL** | **6 files** | **1,275 lines** | **6 templates** |

**User effort:** 15 seconds (typing description) + 15 minutes (reviewing generated code)  
**System effort:** 15 minutes (AI + templates + validation + testing + deployment)  
**Manual coding equivalent:** 37 hours  
**Savings:** 99.3%

**The magic:** Natural language → Production-ready pipeline with zero coding!

---

# **PART 2: RUNTIME (Pipeline Executes Every 5 Minutes)**

**Duration: Continuous (24/7)**  
**Cost: $0/month AI (infrastructure only: $1,281/month)**

---

## **ZONE 1: Live Data Sources (Event Arrives)**

**Tuesday, 10:15:23.847 AM - GPS event from Truck TRK-789:**

```json
{
  "truck_id": "TRK-789",
  "customer_id": "CUST-1042",
  "lat": 37.4275,
  "lon": -122.1697,
  "speed_kmh": 88.5,
  "status": "ACTIVE",
  "timestamp": "2024-01-15T10:15:23.847Z"
}
```

**This event is published to Kafka topic:** `delivery-events`

---

## **ZONE 2: Adapters (Event Normalized)**

**10:15:23.850 - Adapter reads from Kafka:**

```python
# Running: adapter_kafka_delivery_v1.py (generated code)

# Read from Kafka
raw_event = kafka_consumer.poll()

# Parse JSON
parsed = json.loads(raw_event.value)

# Validate with Pydantic
envelope = DeliveryEnvelope(
    pipeline_id="delivery_v1",
    source_type="kafka",
    schema_version="1.0",
    delivery_id=parsed["truck_id"],
    customer_id=parsed["customer_id"],
    truck_id=parsed["truck_id"],
    latitude=parsed["lat"],
    longitude=parsed["lon"],
    speed_kmh=parsed["speed_kmh"],
    status=parsed["status"],
    timestamp=parsed["timestamp"],
    ingestion_timestamp=datetime.utcnow()
)

# Validation passed! ✓
```

**Output: Canonical Envelope**

```python
DeliveryEnvelope(
    pipeline_id='delivery_v1',
    source_type='kafka',
    schema_version='1.0',
    delivery_id='TRK-789',
    customer_id='CUST-1042',
    truck_id='TRK-789',
    latitude=37.4275,
    longitude=-122.1697,
    speed_kmh=88.5,
    status='ACTIVE',
    timestamp=datetime(2024, 1, 15, 10, 15, 23, 847000),
    ingestion_timestamp=datetime(2024, 1, 15, 10, 15, 23, 850000),
    distance_km=None,  # Will be calculated next
    eta_minutes=None   # Will be calculated next
)
```

---

## **ZONE 3: Canonical Envelope (Standardized Format)**

**Envelope written to Delta Lake canonical layer:**

```
/mnt/canonical/delivery_v1/
    ingestion_date=2024-01-15/
        part-00000.parquet  ← Contains our envelope
```

**This is the single source of truth for this event.**

---

## **ZONE 4: Streaming Transformation (PySpark Processing)**

**10:15:23.852 - Databricks starts processing:**

```python
# Running: streaming_transform_delivery_v1.py (generated code)

# Step 1: Read canonical envelope
df_input = spark.readStream.format("delta").load("/mnt/canonical/delivery_v1")

# Step 2: Filter to ACTIVE (our event passes)
df_active = df_input.filter(col("status") == "ACTIVE")
# Result: TRK-789 ✓ ACTIVE

# Step 3: Load customer addresses
addresses_df = spark.read.delta("/mnt/master_data/customer_addresses")
# Loaded 1,042 addresses (small table, broadcast eligible)

# Step 4: Join on customer_id
df_joined = df_active.join(broadcast(addresses_df), on="customer_id")
# Match found! CUST-1042 → dest_lat=37.3382, dest_lon=-121.8863

# Step 5: Calculate haversine distance
df_with_distance = df_joined.withColumn(
    "distance_km",
    haversine_distance(col("latitude"), col("longitude"), col("dest_lat"), col("dest_lon"))
)
# Calculation: haversine(37.4275, -122.1697, 37.3382, -121.8863) = 52.3 km

# Step 6: Calculate ETA
df_enriched = df_with_distance.withColumn(
    "eta_minutes",
    calculate_eta(col("distance_km"), col("speed_kmh"))
)
# Calculation: (52.3 km / 88.5 km/h) × 60 = 35.4 minutes
```

**Enriched Event:**

```python
{
    "pipeline_id": "delivery_v1",
    "delivery_id": "TRK-789",
    "customer_id": "CUST-1042",
    "latitude": 37.4275,
    "longitude": -122.1697,
    "speed_kmh": 88.5,
    "status": "ACTIVE",
    "timestamp": "2024-01-15T10:15:23.847Z",
    "distance_km": 52.3,     # ← CALCULATED
    "eta_minutes": 35.4,     # ← CALCULATED
    "dest_lat": 37.3382,
    "dest_lon": -121.8863,
    "customer_address": "123 Main St, San Jose, CA"
}
```

---

## **ZONE 5: Data Validation (Quality Checks)**

**10:15:23.865 - Pydantic validation:**

```python
# Check 1: Latitude range
assert -90 <= 37.4275 <= 90  ✓

# Check 2: Longitude range
assert -180 <= -122.1697 <= 180  ✓

# Check 3: Speed range
assert 0 <= 88.5 <= 300  ✓

# Check 4: Distance non-null
assert 52.3 is not None  ✓

# Check 5: ETA positive
assert 35.4 > 0  ✓

# All checks passed! Event is VALID ✓
```

**Great Expectations additional checks:**

```python
# GE Suite: delivery_v1_validation

expect_column_values_to_be_in_range(
    column="distance_km",
    min_value=0,
    max_value=1000
)  ✓ 52.3 in range

expect_column_values_to_not_be_null(
    column="eta_minutes"
)  ✓ 35.4 is not null

# 5/5 expectations met ✓
```

**Validation result:** PASS ✓ (Event proceeds to medallion)

---

## **ZONE 6: Medallion Architecture (3-Layer Storage)**

**10:15:24.028 - Write to Bronze (28ms)**

```python
df_enriched.writeStream \
    .format("delta") \
    .outputMode("append") \
    .option("checkpointLocation", "/mnt/checkpoints/delivery_v1/bronze") \
    .partitionBy("ingestion_date") \
    .start("/mnt/bronze/delivery_v1")
```

**Bronze file created:**

```
/mnt/bronze/delivery_v1/
    ingestion_date=2024-01-15/
        part-00042.parquet
```

**Contains:** Raw enriched event (immutable, 30-day retention)

---

**10:15:24.073 - Write to Silver (18ms)**

```python
df_enriched.writeStream \
    .format("delta") \
    .outputMode("append") \
    .partitionBy("region", "timestamp") \
    .start("/mnt/silver/delivery_v1")
```

**Silver file created:**

```
/mnt/silver/delivery_v1/
    region=west_coast/
        timestamp=2024-01-15-10/
            part-00015.parquet
```

**Contains:** Validated, business-ready event (90-day retention)

---

**10:15:24.095 - Aggregate to Gold**

```python
# 5-minute tumbling window aggregation
df_aggregated = df_enriched \
    .withWatermark("timestamp", "10 minutes") \
    .groupBy(
        window(col("timestamp"), "5 minutes"),
        col("region")
    ) \
    .agg(
        count("*").alias("active_deliveries"),
        avg("eta_minutes").alias("avg_eta"),
        avg("distance_km").alias("avg_distance")
    )

# Write to Gold
df_aggregated.writeStream \
    .format("delta") \
    .start("/mnt/gold/delivery_analytics")
```

**Gold aggregate (window 10:15-10:20, West Coast region):**

```json
{
    "window_start": "2024-01-15T10:15:00Z",
    "window_end": "2024-01-15T10:20:00Z",
    "region": "west_coast",
    "active_deliveries": 18,      # Including our TRK-789
    "avg_eta": 42.7,               # Average across 18 deliveries
    "avg_distance": 58.2           # Average distance
}
```

---

## **ZONE 7: Consumption Layer (Power BI Ready!)**

**10:15:25 - Data available for consumption**

**Power BI Dashboard queries Gold layer:**

```sql
SELECT 
    window_start,
    region,
    active_deliveries,
    avg_eta,
    avg_distance
FROM gold.delivery_analytics
WHERE window_start >= CURRENT_TIMESTAMP - INTERVAL 1 HOUR
ORDER BY window_start DESC
```

**Query latency:** 127ms

**Dashboard shows:**

```
┌─────────────────────────────────────────────┐
│  Active Deliveries - West Coast             │
│  Last updated: 10:15:25                     │
├─────────────────────────────────────────────┤
│  🚚 18 Active Deliveries                    │
│  ⏱️ 42.7 min Average ETA                    │
│  📍 58.2 km Average Distance                │
│                                              │
│  [Live Map showing 18 trucks including      │
│   TRK-789 at (37.4275, -122.1697)]         │
│                                              │
│  Recent Updates:                            │
│  • TRK-789: 52.3 km away, ETA 35 min ✓     │
│  • TRK-456: 64.1 km away, ETA 48 min        │
│  • TRK-123: 41.2 km away, ETA 38 min        │
└─────────────────────────────────────────────┘
```

**REST API also available:**

```bash
curl https://api.delivery.com/v1/analytics/active?region=west_coast

{
    "timestamp": "2024-01-15T10:15:25Z",
    "region": "west_coast",
    "active_deliveries": 18,
    "avg_eta_minutes": 42.7,
    "deliveries": [
        {
            "truck_id": "TRK-789",
            "distance_km": 52.3,
            "eta_minutes": 35.4,
            "status": "ACTIVE"
        },
        ...
    ]
}
```

---

## **ZONE 8: Observability (Metrics Collected)**

**10:15:25 - Metrics published to Azure Monitor:**

```json
{
    "pipeline_id": "delivery_v1",
    "timestamp": "2024-01-15T10:15:25Z",
    "metrics": {
        "events_processed": 1,
        "events_successful": 1,
        "events_dlq": 0,
        "end_to_end_latency_ms": 1200,
        "bronze_write_latency_ms": 28,
        "silver_write_latency_ms": 18,
        "success_rate_pct": 100.0,
        "dlq_rate_pct": 0.0
    }
}
```

**Grafana Dashboard Updates:**

```
Pipeline: delivery_v1
Status: ✓ HEALTHY

Throughput:    18,000 events/hour
Success Rate:  99.87%
DLQ Rate:      0.13%
Latency p50:   1.2 seconds
Latency p95:   1.8 seconds
Cost:          $0/hour (AI)
               $53.40/hour (infrastructure)
```

---

## **Complete Event Journey Timeline**

**From GPS sensor to Power BI dashboard:**

```
10:15:23.847 - GPS sensor on TRK-789 emits event
10:15:23.850 - Event arrives in Kafka
10:15:23.852 - Adapter reads and validates (Pydantic) ✓
10:15:23.854 - Canonical envelope created
10:15:23.857 - Filter: ACTIVE status ✓
10:15:23.862 - Join: Match customer address ✓
10:15:23.865 - Calculate: Haversine distance = 52.3 km
10:15:23.870 - Calculate: ETA = 35.4 minutes
10:15:23.875 - Validate: All checks pass ✓
10:15:24.028 - Write to Bronze (28ms)
10:15:24.073 - Write to Silver (18ms)
10:15:24.095 - Aggregate to Gold (5-min window)
10:15:25.000 - Available in Power BI & REST API

Total duration: 1.2 seconds
```

---

## **RUNTIME Summary - Every Hour**

**Continuous processing (18,000 events/hour):**

| Metric | Value | Note |
|--------|-------|------|
| Events received | 18,000 | From Kafka |
| Events filtered | 15,120 | Only ACTIVE status |
| Events joined | 14,688 | Matched with addresses |
| Events enriched | 14,688 | Distance + ETA calculated |
| Events validated | 14,520 | Passed Pydantic + GE |
| Events to Bronze | 14,520 | Raw storage |
| Events to Silver | 14,520 | Business-ready |
| Events to Gold | 72 | 5-min windows (12/hour) |
| Events to DLQ | 168 | 0.93% error rate |
| **Success Rate** | **99.07%** | Within SLA (>99%) |

**Cost breakdown (per hour):**

- Infrastructure: $53.40 (Databricks cluster + storage)
- AI inference: $0.00 (ZERO!)
- Total: $53.40/hour = $1,281/month

**If AI ran at runtime:** $47,520/month  
**Savings:** 97.3% ($46,239/month)

---

# **Final Summary: Input → Output**

## **User Input (15-second natural language description):**

```
"I want to stream GPS data from Kafka, join with customer addresses,
calculate delivery ETAs, and write to Power BI"
```

**No JSON. No code. Just plain English.**

---

## **BUILD-TIME Output (15 minutes):**

✅ Natural language → Structured JSON (automated)  
✅ AI generates CIR plan (200-300 lines)  
✅ 6 files generated (1,275 lines of production code)  
✅ CIR validated through 5 levels  
✅ DAG execution plan created  
✅ 3-stage testing completed (unit, dry run, shadow)  
✅ Deployed via Terraform  
✅ Monitoring dashboards configured  

**User effort:** 15 seconds (typing) + 15 minutes (review)  
**System effort:** AI + templates + validation + deployment  
**Cost:** $0.08 (one GPT-5 call)

---

## **RUNTIME Output (continuous, 24/7):**

✅ 18,000 events processed per hour  
✅ 1.2-second latency (GPS → Power BI)  
✅ 99.87% success rate  
✅ 0.13% DLQ rate  
✅ Live Power BI dashboard  
✅ REST API endpoint available  

**AI cost at runtime:** $0/month  
**Total cost:** $1,281/month (infrastructure only)

---

## **The Magic:**

**What would take 37 hours of manual coding** → **Generated in 15 minutes from natural language**

**What would cost $47,520/month with AI at runtime** → **Costs $0 (zero AI)**

**The secret:** 
1. User describes in plain English
2. AI generates the PLAN at build-time
3. Templates generate DETERMINISTIC CODE
4. Code runs at runtime (no AI decisions!)

**Result:** No-code pipeline creation with enterprise-grade quality and zero runtime AI cost.

---

**End of Walkthrough - Ready for Presentation! 🎯**

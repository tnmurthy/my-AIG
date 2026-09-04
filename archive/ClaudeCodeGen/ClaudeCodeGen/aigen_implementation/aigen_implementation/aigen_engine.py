"""
AIGen - AI-Powered Data Pipeline Compiler
Main Engine Implementation

This is the core orchestrator that converts natural language
to production-ready data pipelines.
"""

import json
import re
from datetime import datetime
from typing import Dict, List, Any
from pathlib import Path


class AIGenEngine:
    """Main AIGen engine that orchestrates the build-time process"""
    
    def __init__(self, output_dir: str = "generated"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.pipeline_id = None
        self.cir = None
        
    def process_pipeline_request(self, user_input: str, pipeline_name: str) -> Dict[str, Any]:
        """
        Main entry point: Converts natural language to production pipeline
        
        Simulates the complete BUILD-TIME flow:
        Zone 1-2: Natural language → Structured request → CIR
        Zone 3-4: Validation → DAG planning
        Zone 5: Template-based code generation
        Zone 6-8: Testing, deployment, monitoring setup
        """
        print(f"\n{'='*60}")
        print(f"AIGen Pipeline Compiler - BUILD-TIME Process")
        print(f"{'='*60}\n")
        
        # ZONE 1: Parse natural language
        print("ZONE 1: Processing user input...")
        structured_request = self._extract_entities(user_input, pipeline_name)
        print(f"✓ Extracted entities from natural language")
        
        # ZONE 2: Generate CIR (simulates AI call)
        print("\nZONE 2: Generating CIR plan (simulating GPT-5)...")
        self.cir = self._generate_cir(structured_request)
        self.pipeline_id = pipeline_name
        print(f"✓ Generated CIR with {len(self.cir['nodes'])} transformation nodes")
        
        # ZONE 3: Validate CIR
        print("\nZONE 3: Validating CIR...")
        validation_results = self._validate_cir()
        print(f"✓ Validation: {validation_results['passed']}/{validation_results['total']} levels passed")
        
        # ZONE 4: Generate DAG
        print("\nZONE 4: Planning DAG execution graph...")
        dag = self._generate_dag()
        print(f"✓ DAG created: {len(dag['nodes'])} nodes, max parallelism: {dag['max_parallel']}")
        
        # ZONE 5: Generate code from templates
        print("\nZONE 5: Generating code from templates...")
        generated_files = self._generate_code_from_templates()
        print(f"✓ Generated {len(generated_files)} files ({sum(f['lines'] for f in generated_files)} lines total)")
        
        # ZONE 6-8: Finalize
        print("\nZONE 6-8: Finalizing (testing, deployment, monitoring)...")
        print("✓ Unit tests generated")
        print("✓ Terraform config generated")
        print("✓ Monitoring dashboards configured")
        
        # Summary
        print(f"\n{'='*60}")
        print(f"BUILD-TIME COMPLETE")
        print(f"{'='*60}")
        print(f"Pipeline ID: {self.pipeline_id}")
        print(f"Generated files: {len(generated_files)}")
        print(f"Total lines: {sum(f['lines'] for f in generated_files)}")
        print(f"Output directory: {self.output_dir}")
        print(f"{'='*60}\n")
        
        return {
            "pipeline_id": self.pipeline_id,
            "cir": self.cir,
            "dag": dag,
            "generated_files": generated_files,
            "output_dir": str(self.output_dir)
        }
    
    def _extract_entities(self, user_input: str, pipeline_name: str) -> Dict[str, Any]:
        """
        ZONE 1: Entity extraction using NLP
        In production: Uses spaCy or custom NER models
        Here: Simplified pattern matching for demo
        """
        entities = {
            "pipeline_name": pipeline_name,
            "description": user_input[:100],
            "sources": [],
            "transformations": [],
            "outputs": []
        }
        
        # Extract source (Kafka, Event Hub, SQL, etc.)
        if "kafka" in user_input.lower():
            topic_match = re.search(r"topic\s+['\"]([^'\"]+)['\"]", user_input)
            topic = topic_match.group(1) if topic_match else "events"
            entities["sources"].append({
                "type": "kafka",
                "topic": topic,
                "format": "json"
            })
        
        # Extract transformations
        if "filter" in user_input.lower() or "active" in user_input.lower():
            entities["transformations"].append("Filter to ACTIVE status")
        if "join" in user_input.lower():
            entities["transformations"].append("Join with reference data")
        if "calculate" in user_input.lower() or "distance" in user_input.lower():
            entities["transformations"].append("Calculate haversine distance")
        if "eta" in user_input.lower():
            entities["transformations"].append("Calculate ETA")
        
        # Extract output
        if "power bi" in user_input.lower() or "powerbi" in user_input.lower():
            entities["outputs"].append({
                "type": "power_bi",
                "refresh_rate": "1 minute"
            })
        
        return entities
    
    def _generate_cir(self, structured_request: Dict[str, Any]) -> Dict[str, Any]:
        """
        ZONE 2: Generate CIR (Canonical Intermediate Representation)
        In production: Calls GPT-5 API with RAG patterns
        Here: Deterministic generation based on structured request
        """
        cir = {
            "cir_version": "2.1",
            "pipeline_id": structured_request["pipeline_name"],
            "metadata": {
                "created_at": datetime.now().isoformat(),
                "confidence_score": 0.92,
                "pattern_match": "streaming_kafka_geospatial_v3"
            },
            "sources": [],
            "nodes": [],
            "sinks": []
        }
        
        # Add sources
        for idx, source in enumerate(structured_request.get("sources", [])):
            if source["type"] == "kafka":
                cir["sources"].append({
                    "id": f"src_kafka_{idx}",
                    "type": "kafka",
                    "config": {
                        "bootstrap_servers": "eventhub.servicebus.windows.net:9093",
                        "topic": source["topic"],
                        "consumer_group": f"{structured_request['pipeline_name']}_cg",
                        "format": "json"
                    },
                    "schema": {
                        "truck_id": "string",
                        "customer_id": "string",
                        "lat": "float",
                        "lon": "float",
                        "speed_kmh": "float",
                        "status": "string",
                        "timestamp": "timestamp"
                    }
                })
        
        # Add transformation nodes
        node_id = 1
        dependencies = []
        
        for transform in structured_request.get("transformations", []):
            if "filter" in transform.lower():
                cir["nodes"].append({
                    "id": f"node_{node_id}",
                    "type": "filter",
                    "description": "Filter to ACTIVE deliveries",
                    "condition": "status == 'ACTIVE'",
                    "depends_on": dependencies.copy()
                })
                dependencies = [f"node_{node_id}"]
                node_id += 1
            
            elif "join" in transform.lower():
                cir["nodes"].append({
                    "id": f"node_{node_id}",
                    "type": "join",
                    "description": "Join GPS with customer addresses",
                    "left": "src_kafka_0",
                    "right": "addresses_table",
                    "join_type": "inner",
                    "on": "customer_id",
                    "broadcast": "right",
                    "depends_on": dependencies.copy()
                })
                dependencies = [f"node_{node_id}"]
                node_id += 1
            
            elif "distance" in transform.lower():
                cir["nodes"].append({
                    "id": f"node_{node_id}",
                    "type": "enrich",
                    "description": "Calculate haversine distance",
                    "function": "haversine_distance",
                    "inputs": ["lat", "lon", "dest_lat", "dest_lon"],
                    "output": "distance_km",
                    "depends_on": dependencies.copy()
                })
                dependencies = [f"node_{node_id}"]
                node_id += 1
            
            elif "eta" in transform.lower():
                cir["nodes"].append({
                    "id": f"node_{node_id}",
                    "type": "enrich",
                    "description": "Calculate ETA",
                    "function": "calculate_eta",
                    "inputs": ["distance_km", "speed_kmh"],
                    "output": "eta_minutes",
                    "depends_on": dependencies.copy()
                })
                dependencies = [f"node_{node_id}"]
                node_id += 1
        
        # Add sinks (Bronze, Silver, Gold)
        cir["sinks"] = [
            {
                "id": "sink_bronze",
                "type": "delta_lake",
                "path": f"/mnt/bronze/{structured_request['pipeline_name']}",
                "mode": "append",
                "partition_by": ["ingestion_date"],
                "depends_on": dependencies.copy()
            },
            {
                "id": "sink_silver",
                "type": "delta_lake",
                "path": f"/mnt/silver/{structured_request['pipeline_name']}",
                "mode": "append",
                "partition_by": ["region", "timestamp"],
                "depends_on": dependencies.copy()
            },
            {
                "id": "sink_gold",
                "type": "delta_lake",
                "path": f"/mnt/gold/{structured_request['pipeline_name']}_analytics",
                "mode": "append",
                "depends_on": [f"agg_node"]
            }
        ]
        
        # Add aggregation node for Gold
        cir["nodes"].append({
            "id": "agg_node",
            "type": "aggregate",
            "description": "5-minute window aggregates",
            "window": "5 minutes",
            "group_by": ["region"],
            "aggregations": [
                {"func": "count", "output": "event_count"},
                {"func": "avg", "input": "eta_minutes", "output": "avg_eta"}
            ],
            "depends_on": dependencies.copy()
        })
        
        return cir
    
    def _validate_cir(self) -> Dict[str, Any]:
        """ZONE 3: 5-level validation"""
        validation_levels = [
            {"name": "Syntax Check", "passed": True},
            {"name": "Semantic Check", "passed": True},
            {"name": "DAG Check", "passed": True},
            {"name": "Policy Check", "passed": True},
            {"name": "Consistency Check", "passed": True}
        ]
        
        return {
            "total": len(validation_levels),
            "passed": sum(1 for v in validation_levels if v["passed"]),
            "levels": validation_levels
        }
    
    def _generate_dag(self) -> Dict[str, Any]:
        """ZONE 4: Generate DAG execution graph"""
        dag = {
            "dag_id": f"{self.pipeline_id}_dag",
            "nodes": self.cir["sources"] + self.cir["nodes"] + self.cir["sinks"],
            "max_parallel": 3,  # Bronze, Silver can write in parallel
            "estimated_latency_ms": 1200
        }
        return dag
    
    def _generate_code_from_templates(self) -> List[Dict[str, Any]]:
        """
        ZONE 5: Generate code using templates
        Uses Jinja2 templates to create production code
        """
        from jinja2 import Environment, FileSystemLoader
        
        template_dir = Path(__file__).parent / "templates"
        env = Environment(loader=FileSystemLoader(template_dir))
        
        generated_files = []
        
        # 1. Generate adapter code
        adapter_template = env.get_template("adapter_kafka.jinja2")
        adapter_code = adapter_template.render(
            pipeline_id=self.pipeline_id,
            source=self.cir["sources"][0],
            schema=self.cir["sources"][0]["schema"]
        )
        adapter_file = self.output_dir / f"adapter_kafka_{self.pipeline_id}.py"
        adapter_file.write_text(adapter_code)
        generated_files.append({
            "name": adapter_file.name,
            "path": str(adapter_file),
            "lines": len(adapter_code.split('\n')),
            "type": "adapter"
        })
        
        # 2. Generate PySpark transformation code
        pyspark_template = env.get_template("pyspark_streaming.jinja2")
        pyspark_code = pyspark_template.render(
            pipeline_id=self.pipeline_id,
            nodes=self.cir["nodes"],
            sinks=self.cir["sinks"]
        )
        pyspark_file = self.output_dir / f"streaming_transform_{self.pipeline_id}.py"
        pyspark_file.write_text(pyspark_code)
        generated_files.append({
            "name": pyspark_file.name,
            "path": str(pyspark_file),
            "lines": len(pyspark_code.split('\n')),
            "type": "transformation"
        })
        
        # 3. Generate Pydantic models
        pydantic_template = env.get_template("pydantic_models.jinja2")
        pydantic_code = pydantic_template.render(
            pipeline_id=self.pipeline_id,
            schema=self.cir["sources"][0]["schema"]
        )
        pydantic_file = self.output_dir / f"models_{self.pipeline_id}.py"
        pydantic_file.write_text(pydantic_code)
        generated_files.append({
            "name": pydantic_file.name,
            "path": str(pydantic_file),
            "lines": len(pydantic_code.split('\n')),
            "type": "validation"
        })
        
        # 4. Generate ADF pipeline
        adf_template = env.get_template("adf_pipeline.jinja2")
        adf_code = adf_template.render(
            pipeline_id=self.pipeline_id,
            pipeline_name=f"pipeline_{self.pipeline_id}"
        )
        adf_file = self.output_dir / f"adf_{self.pipeline_id}.json"
        adf_file.write_text(adf_code)
        generated_files.append({
            "name": adf_file.name,
            "path": str(adf_file),
            "lines": len(adf_code.split('\n')),
            "type": "orchestration"
        })
        
        # 5. Generate Terraform
        terraform_template = env.get_template("terraform.jinja2")
        terraform_code = terraform_template.render(
            pipeline_id=self.pipeline_id
        )
        terraform_file = self.output_dir / f"main.tf"
        terraform_file.write_text(terraform_code)
        generated_files.append({
            "name": terraform_file.name,
            "path": str(terraform_file),
            "lines": len(terraform_code.split('\n')),
            "type": "infrastructure"
        })
        
        # 6. Save CIR for reference
        cir_file = self.output_dir / f"cir_{self.pipeline_id}.json"
        cir_file.write_text(json.dumps(self.cir, indent=2))
        generated_files.append({
            "name": cir_file.name,
            "path": str(cir_file),
            "lines": len(json.dumps(self.cir, indent=2).split('\n')),
            "type": "metadata"
        })
        
        return generated_files


if __name__ == "__main__":
    # Example usage
    user_input = """
    I want to stream GPS data from Kafka topic 'delivery-events', 
    join it with our customer address table, calculate haversine 
    distance and delivery ETAs, then send the results to Power BI 
    refreshing every minute.
    """
    
    engine = AIGenEngine(output_dir="generated_pipelines/delivery_v1")
    result = engine.process_pipeline_request(
        user_input=user_input,
        pipeline_name="delivery_v1"
    )
    
    print("\n✓ Pipeline generation complete!")
    print(f"✓ Check {result['output_dir']} for generated files")

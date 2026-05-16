import json
from src.contracts.cir import CIR, FieldMapping, TransformationNode
import uuid

class AIBrain:
    """
    Zone 2-3: AI Brain (Azure OpenAI GPT-4o)
    Maps natural language lineage/docs to a structured CIR.
    """
    def __init__(self, use_mock=True):
        self.use_mock = use_mock

    def generate_cir(self, lineage_doc: dict) -> CIR:
        if self.use_mock:
            return self._mock_generate(lineage_doc)
        
        # In a real scenario, this would call GPT-4o with a system prompt
        # that enforces the CIR JSON schema.
        print("Zone 2: AI Brain - Interpreting intent via LLM...")
        pass

    def _mock_generate(self, lineage_doc: dict) -> CIR:
        """Mocked AI interpretation of lineage document"""
        pipeline_id = f"pipeline_{uuid.uuid4().hex[:8]}"
        
        # Simulate mapping logic
        mappings = [
            FieldMapping(source_field="dt", target_field="date", data_type="datetime"),
            FieldMapping(source_field="city_name", target_field="city", data_type="string"),
            FieldMapping(source_field="rate22", target_field="price_22k", data_type="float"),
            FieldMapping(source_field="rate24", target_field="price_24k", data_type="float"),
            FieldMapping(source_field="src", target_field="source", data_type="string")
        ]

        # Simulate DAG construction
        dag = [
            TransformationNode(
                id="ingest_raw", 
                type="INGEST", 
                description="Ingest from REST API",
                outputs=["bronze_table"]
            ),
            TransformationNode(
                id="clean_data", 
                type="CLEAN", 
                description="Type conversion and cleaning",
                inputs=["bronze_table"],
                outputs=["silver_table"]
            ),
            TransformationNode(
                id="aggregate_kpis", 
                type="AGGREGATE", 
                description="Calculate daily averages",
                inputs=["silver_table"],
                outputs=["gold_table"]
            )
        ]

        return CIR(
            pipeline_id=pipeline_id,
            source_metadata=lineage_doc.get("source", {}),
            target_schema=lineage_doc.get("target", {}),
            mappings=mappings,
            dag=dag,
            confidence_score=0.95,
            audit_metadata={"brain": "GPT-4o", "template_version": "v3"}
        )

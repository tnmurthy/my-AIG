from jinja2 import Environment, FileSystemLoader
from src.contracts.cir import CIR
from datetime import datetime
import os

class ExecutionBrain:
    """
    Zone 6-7: Execution Brain
    Deterministic code generation using Jinja2 templates.
    """
    def __init__(self, template_dir="src/templates"):
        self.env = Environment(loader=FileSystemLoader(template_dir))

    def generate_artifacts(self, cir: CIR, envelope_model: str, contract_module: str = "src.contracts.runtime_envelope") -> str:
        print(f"Zone 6: Execution Brain - Rendering artifacts for {cir.pipeline_id}...")
        
        template = self.env.get_template("pyspark_job.j2")
        
        # Mapping objects to dicts for Jinja2
        mappings_dict = [m.model_dump() for m in cir.mappings]
        
        code = template.render(
            pipeline_id=cir.pipeline_id,
            timestamp=datetime.now().isoformat(),
            mappings=mappings_dict,
            envelope_model=envelope_model,
            contract_module=contract_module,
            input_file=f"data/medallion/bronze/{cir.pipeline_id}_raw.json",
            output_file=f"data/medallion/silver/{cir.pipeline_id}_clean.json"
        )
        
        # Save the generated code
        artifact_path = f"src/runtime/generated_{cir.pipeline_id}.py"
        with open(artifact_path, "w") as f:
            f.write(code)
            
        print(f"Zone 7: Artifact generated at {artifact_path}")
        return artifact_path

import json
import os
from src.brains.ai_brain import AIBrain
from src.brains.planner_brain import PlannerBrain
from src.brains.execution_brain import ExecutionBrain
from src.runtime.engine import AIGenRuntime

def main():
    print("AIGen: AI-Powered Data Pipeline Compiler")
    print("="*50)
    
    # --- PHASE 1: BUILD-TIME ---
    print("\nPHASE 1: BUILD-TIME (Design & Deployment)")
    
    # 1. Zone 1: Input
    with open("src/examples/daily_rates_lineage.json", "r") as f:
        lineage_doc = json.load(f)
    
    # 2. Zone 2-3: AI Brain
    ai_brain = AIBrain(use_mock=True)
    cir = ai_brain.generate_cir(lineage_doc)
    print(f"Zone 3: CIR generated. Pipeline ID: {cir.pipeline_id}")
    
    # 3. Zone 5: Planner Brain
    planner = PlannerBrain()
    planner.validate_and_plan(cir)
    
    # 4. Zone 6-7: Execution Brain
    execution = ExecutionBrain()
    artifact_path = execution.generate_artifacts(cir, envelope_model="GoldRate")
    
    # --- PHASE 2: RUN-TIME ---
    # In a real system, this happens much later, triggered by data arrival
    print("\n" + "="*50)
    runtime = AIGenRuntime()
    runtime.run_pipeline(artifact_path, "src/examples/raw_data.json")

if __name__ == "__main__":
    # Ensure working directory is set correctly if needed
    main()

import json
import os
from src.brains.ai_brain import AIBrain
from src.brains.planner_brain import PlannerBrain
from src.brains.execution_brain import ExecutionBrain
from src.runtime.engine import AIGenRuntime

import argparse

def main(lineage_path, raw_data_path, contract_module, envelope_model):
    print("AIGen: AI-Powered Data Pipeline Compiler")
    print("="*50)
    
    # --- PHASE 1: BUILD-TIME ---
    print("\nPHASE 1: BUILD-TIME (Design & Deployment)")
    
    # 1. Zone 1: Input
    with open(lineage_path, "r") as f:
        lineage_doc = json.load(f)
    
    # 2. Zone 2-3: AI Brain
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key:
        print("Zone 2: Found GEMINI_API_KEY in environment. Running in LIVE API mode.")
        ai_brain = AIBrain(use_mock=False)
    else:
        print("Zone 2: GEMINI_API_KEY NOT found in environment. Falling back to MOCK mode.")
        ai_brain = AIBrain(use_mock=True)
        
    cir = ai_brain.generate_cir(lineage_doc)
    print(f"Zone 3: CIR generated. Pipeline ID: {cir.pipeline_id}")
    
    # 3. Zone 5: Planner Brain
    planner = PlannerBrain()
    planner.validate_and_plan(cir)
    
    # 4. Zone 6-7: Execution Brain
    execution = ExecutionBrain()
    artifact_path = execution.generate_artifacts(cir, envelope_model=envelope_model, contract_module=contract_module)
    
    # --- PHASE 2: RUN-TIME ---
    # In a real system, this happens much later, triggered by data arrival
    print("\n" + "="*50)
    runtime = AIGenRuntime()
    runtime.run_pipeline(artifact_path, raw_data_path)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AIGen Pipeline Compiler")
    parser.add_argument("--lineage", default="projects/telangana_live/daily_rates_lineage.json")
    parser.add_argument("--raw-data", default="projects/telangana_live/raw_data.json")
    parser.add_argument("--contract-module", default="projects.telangana_live.contracts")
    parser.add_argument("--envelope-model", default="GoldRate")
    args = parser.parse_args()
    
    main(args.lineage, args.raw_data, args.contract_module, args.envelope_model)


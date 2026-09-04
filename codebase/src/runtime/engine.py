import importlib.util
import os
import json
import pandas as pd

class AIGenRuntime:
    """
    Phase 2: Runtime Engine (Zero AI)
    Executes the generated artifacts deterministically.
    """
    def run_pipeline(self, artifact_path: str, raw_data_path: str):
        print("\nPHASE 2: RUNTIME START (ZERO AI STRICT MODE)")
        
        # 1. Load the generated module
        module_name = os.path.basename(artifact_path).replace(".py", "")
        spec = importlib.util.spec_from_file_location(module_name, artifact_path)
        gen_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(gen_module)
        
        # 2. Prepare Bronze (Raw)
        # In real life, this would be an Event Hub trigger or ADF job
        pipeline_id = module_name.replace("generated_", "")
        bronze_path = f"data/medallion/bronze/{pipeline_id}_raw.json"
        
        with open(raw_data_path, "r") as f_src:
            raw_data = json.load(f_src)
            with open(bronze_path, "w") as f_dst:
                json.dump(raw_data, f_dst, indent=2)
        
        print(f"Zone 1: Raw data landed in BRONZE layer: {bronze_path}")

        # 3. Run Ingestion/Cleaning (Silver)
        silver_path = f"data/medallion/silver/{pipeline_id}_clean.json"
        gen_module.run_job(bronze_path, silver_path)
        
        # 4. Aggregation (Gold)
        print("Zone 6: Generating GOLD layer aggregations...")
        self._generate_gold(silver_path, pipeline_id)
        
        print("RUNTIME COMPLETE. Zero AI calls made.")

    def _generate_gold(self, silver_path: str, pipeline_id: str):
        df = pd.read_json(silver_path)
        
        # Simple aggregation logic (Mocking a SQL serving layer)
        if 'city' in df.columns and 'price_24k' in df.columns:
            gold_df = df.groupby('city')['price_24k'].mean().reset_index()
            gold_df.columns = ['city', 'avg_price_24k']
            
            gold_path = f"data/medallion/gold/{pipeline_id}_summary.json"
            gold_df.to_json(gold_path, orient='records', indent=2)
            print(f"Zone 7: GOLD layer summary created: {gold_path}")
            print("\n--- GOLD DATA ---")
            print(gold_df.to_string(index=False))

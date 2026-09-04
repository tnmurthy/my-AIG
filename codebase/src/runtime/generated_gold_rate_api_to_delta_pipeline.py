"""
AIGen Generated PySpark Job
Pipeline: gold_rate_api_to_delta_pipeline
Generated at: 2026-05-27T09:22:55.837982
Mode: Zero AI Strict
"""
import pandas as pd
from datetime import datetime
from src.contracts.runtime_envelope import GoldRate

def run_job(input_path, output_path):
    print("Running generated job for gold_rate_api_to_delta_pipeline...")
    
    # 1. Ingest
    df = pd.read_json(input_path)
    
    # 2. Map and Clean (Deterministic)
    mappings = [{'source_field': 'dt', 'target_field': 'date', 'transformation': None, 'data_type': 'date', 'confidence': 1.0}, {'source_field': 'city_name', 'target_field': 'city', 'transformation': None, 'data_type': 'string', 'confidence': 1.0}, {'source_field': 'rate22', 'target_field': 'price_22k', 'transformation': 'Ensure positive float', 'data_type': 'float', 'confidence': 1.0}, {'source_field': 'rate24', 'target_field': 'price_24k', 'transformation': 'Ensure positive float', 'data_type': 'float', 'confidence': 1.0}, {'source_field': 'src', 'target_field': 'source', 'transformation': None, 'data_type': 'string', 'confidence': 1.0}]
    
    clean_data = []
    for _, row in df.iterrows():
        mapped_row = {}
        for m in mappings:
            source = m['source_field']
            target = m['target_field']
            val = row.get(source)
            
            # Type casting based on CIR
            if m['data_type'] == 'float':
                val = float(val)
            elif m['data_type'] == 'datetime':
                val = pd.to_datetime(val)
                
            mapped_row[target] = val
        
        # Runtime Envelope Validation (Zone 4 Contract)
        validated = GoldRate(**mapped_row)
        clean_data.append(validated.model_dump())
    
    # 3. Write to Silver/Gold
    result_df = pd.DataFrame(clean_data)
    result_df.to_json(output_path, orient='records', indent=2)
    print(f"Job complete. Output written to {output_path}")

if __name__ == "__main__":
    run_job("data/medallion/bronze/gold_rate_api_to_delta_pipeline_raw.json", "data/medallion/silver/gold_rate_api_to_delta_pipeline_clean.json")
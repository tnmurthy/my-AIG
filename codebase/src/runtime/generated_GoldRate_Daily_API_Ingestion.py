"""
AIGen Generated PySpark Job
Pipeline: GoldRate_Daily_API_Ingestion
Generated at: 2026-05-27T15:23:20.854519
Mode: Zero AI Strict
"""
import pandas as pd
from datetime import datetime
from projects.telangana_live.contracts import GoldRate

def run_job(input_path, output_path):
    print("Running generated job for GoldRate_Daily_API_Ingestion...")
    
    # 1. Ingest
    df = pd.read_json(input_path)
    
    # 2. Map and Clean (Deterministic)
    mappings = [{'source_field': 'dt', 'target_field': 'date', 'transformation': None, 'data_type': 'DATE', 'confidence': 1.0}, {'source_field': 'city_name', 'target_field': 'city', 'transformation': None, 'data_type': 'STRING', 'confidence': 1.0}, {'source_field': 'rate22', 'target_field': 'price_22k', 'transformation': None, 'data_type': 'FLOAT', 'confidence': 1.0}, {'source_field': 'rate24', 'target_field': 'price_24k', 'transformation': None, 'data_type': 'FLOAT', 'confidence': 1.0}, {'source_field': 'src', 'target_field': 'source', 'transformation': None, 'data_type': 'STRING', 'confidence': 1.0}]
    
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
    run_job("data/medallion/bronze/GoldRate_Daily_API_Ingestion_raw.json", "data/medallion/silver/GoldRate_Daily_API_Ingestion_clean.json")
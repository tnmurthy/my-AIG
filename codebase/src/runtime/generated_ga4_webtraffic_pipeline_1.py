"""
AIGen Generated PySpark Job
Pipeline: ga4_webtraffic_pipeline_1
Generated at: 2026-05-27T15:38:33.593598
Mode: Zero AI Strict
"""
import pandas as pd
from datetime import datetime
from src.examples.web_analytics.contracts import WebTraffic

def run_job(input_path, output_path):
    print("Running generated job for ga4_webtraffic_pipeline_1...")
    
    # 1. Ingest
    df = pd.read_json(input_path)
    
    # 2. Map and Clean (Deterministic)
    mappings = [{'source_field': 'date_str', 'target_field': 'report_date', 'transformation': None, 'data_type': 'date', 'confidence': 1.0}, {'source_field': 'visits', 'target_field': 'sessions', 'transformation': None, 'data_type': 'integer', 'confidence': 1.0}, {'source_field': 'bounce_raw', 'target_field': 'bounce_rate', 'transformation': None, 'data_type': 'float', 'confidence': 1.0}, {'source_field': 'src_campaign', 'target_field': 'campaign', 'transformation': None, 'data_type': 'string', 'confidence': 1.0}]
    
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
        validated = WebTraffic(**mapped_row)
        clean_data.append(validated.model_dump())
    
    # 3. Write to Silver/Gold
    result_df = pd.DataFrame(clean_data)
    result_df.to_json(output_path, orient='records', indent=2)
    print(f"Job complete. Output written to {output_path}")

if __name__ == "__main__":
    run_job("data/medallion/bronze/ga4_webtraffic_pipeline_1_raw.json", "data/medallion/silver/ga4_webtraffic_pipeline_1_clean.json")
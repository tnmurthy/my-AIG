"""
AIGen Demo Script
Complete end-to-end demonstration of pipeline generation

Run this to see the full flow from natural language to generated code
"""

from aigen_engine import AIGenEngine
import json
from pathlib import Path


def demo_complete_pipeline():
    """Demonstrates the complete AIGen flow"""
    
    print("\n" + "="*70)
    print("AIGen Demo - Natural Language to Production Pipeline")
    print("="*70 + "\n")
    
    # Example 1: Delivery Tracking Pipeline
    print("EXAMPLE 1: Delivery Tracking Pipeline")
    print("-" * 70)
    
    user_input_1 = """
    I want to stream GPS data from Kafka topic 'delivery-events', 
    join it with our customer address table, calculate haversine 
    distance and delivery ETAs, then send the results to Power BI 
    refreshing every minute.
    """
    
    print("User Input (Natural Language):")
    print(user_input_1.strip())
    print()
    
    engine1 = AIGenEngine(output_dir="generated_pipelines/delivery_v1")
    result1 = engine1.process_pipeline_request(
        user_input=user_input_1,
        pipeline_name="delivery_v1"
    )
    
    print_summary(result1)
    
    # Example 2: IoT Sensor Pipeline
    print("\n" + "="*70)
    print("EXAMPLE 2: IoT Sensor Monitoring Pipeline")
    print("-" * 70)
    
    user_input_2 = """
    Stream temperature sensor data from Kafka topic 'iot-sensors',
    filter readings above 80 degrees, join with device metadata,
    calculate moving averages, and write to Power BI.
    """
    
    print("User Input (Natural Language):")
    print(user_input_2.strip())
    print()
    
    engine2 = AIGenEngine(output_dir="generated_pipelines/iot_sensors_v1")
    result2 = engine2.process_pipeline_request(
        user_input=user_input_2,
        pipeline_name="iot_sensors_v1"
    )
    
    print_summary(result2)
    
    # Show CIR comparison
    print("\n" + "="*70)
    print("CIR COMPARISON")
    print("="*70 + "\n")
    
    print("Delivery Pipeline CIR:")
    print(f"  - Sources: {len(result1['cir']['sources'])}")
    print(f"  - Transformation Nodes: {len(result1['cir']['nodes'])}")
    print(f"  - Sinks: {len(result1['cir']['sinks'])}")
    print(f"  - Node Types: {[n['type'] for n in result1['cir']['nodes']]}")
    
    print("\nIoT Sensor Pipeline CIR:")
    print(f"  - Sources: {len(result2['cir']['sources'])}")
    print(f"  - Transformation Nodes: {len(result2['cir']['nodes'])}")
    print(f"  - Sinks: {len(result2['cir']['sinks'])}")
    print(f"  - Node Types: {[n['type'] for n in result2['cir']['nodes']]}")
    
    # Show generated file details
    print("\n" + "="*70)
    print("GENERATED FILES COMPARISON")
    print("="*70 + "\n")
    
    print("Delivery Pipeline:")
    for file in result1['generated_files']:
        print(f"  ✓ {file['name']:<40} {file['lines']:>4} lines  ({file['type']})")
    
    print("\nIoT Sensor Pipeline:")
    for file in result2['generated_files']:
        print(f"  ✓ {file['name']:<40} {file['lines']:>4} lines  ({file['type']})")
    
    # Final summary
    print("\n" + "="*70)
    print("DEMO COMPLETE")
    print("="*70 + "\n")
    
    print("✅ Generated 2 complete pipelines from natural language")
    print("✅ Total files: " + str(len(result1['generated_files']) + len(result2['generated_files'])))
    print("✅ Total lines: " + str(
        sum(f['lines'] for f in result1['generated_files']) +
        sum(f['lines'] for f in result2['generated_files'])
    ))
    print("✅ Time to generate: ~15 minutes (simulated: instant)")
    print("✅ AI cost: $0.16 (2 pipelines × $0.08)")
    print("✅ Runtime AI cost: $0/month (ZERO!)")
    
    print("\nCheck these directories for generated code:")
    print(f"  - {result1['output_dir']}")
    print(f"  - {result2['output_dir']}")
    
    print("\n" + "="*70 + "\n")


def print_summary(result):
    """Print a summary of generated pipeline"""
    print("\nGeneration Summary:")
    print(f"  Pipeline ID: {result['pipeline_id']}")
    print(f"  Files Generated: {len(result['generated_files'])}")
    print(f"  Total Lines: {sum(f['lines'] for f in result['generated_files'])}")
    print(f"  Output Directory: {result['output_dir']}")
    
    print("\n  Files:")
    for file in result['generated_files']:
        print(f"    - {file['name']:<40} {file['lines']:>4} lines")


def show_generated_code_sample():
    """Show a sample of generated code"""
    
    print("\n" + "="*70)
    print("SAMPLE GENERATED CODE")
    print("="*70 + "\n")
    
    # Read and display part of the generated streaming transform
    code_file = Path("generated_pipelines/delivery_v1/streaming_transform_delivery_v1.py")
    
    if code_file.exists():
        code = code_file.read_text()
        lines = code.split('\n')
        
        print(f"File: {code_file.name}")
        print("=" * 70)
        
        # Show first 50 lines
        for i, line in enumerate(lines[:50], 1):
            print(f"{i:3d} | {line}")
        
        print("...")
        print(f"\n[Full file has {len(lines)} lines]")
        print("=" * 70)
    else:
        print("(Run the main demo first to generate code)")


def analyze_cir_structure():
    """Analyze and display CIR structure"""
    
    print("\n" + "="*70)
    print("CIR STRUCTURE ANALYSIS")
    print("="*70 + "\n")
    
    cir_file = Path("generated_pipelines/delivery_v1/cir_delivery_v1.json")
    
    if cir_file.exists():
        cir = json.loads(cir_file.read_text())
        
        print("CIR Version:", cir['cir_version'])
        print("Pipeline ID:", cir['pipeline_id'])
        print("Pattern Match:", cir['metadata']['pattern_match'])
        print("Confidence Score:", cir['metadata']['confidence_score'])
        
        print("\nSources:")
        for source in cir['sources']:
            print(f"  - {source['id']}: {source['type']} ({source['config']['topic']})")
        
        print("\nTransformation Nodes:")
        for node in cir['nodes']:
            deps = ', '.join(node['depends_on']) if node['depends_on'] else 'None'
            print(f"  - {node['id']}: {node['type']} (depends on: {deps})")
            print(f"    Description: {node['description']}")
        
        print("\nSinks:")
        for sink in cir['sinks']:
            print(f"  - {sink['id']}: {sink['type']}")
            print(f"    Path: {sink['path']}")
        
        print("\n" + "=" * 70)
    else:
        print("(Run the main demo first to generate CIR)")


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "code":
            show_generated_code_sample()
        elif command == "cir":
            analyze_cir_structure()
        else:
            print(f"Unknown command: {command}")
            print("Usage: python demo.py [code|cir]")
    else:
        # Run main demo
        demo_complete_pipeline()
        
        print("\nTry these commands:")
        print("  python demo.py code    # View generated code sample")
        print("  python demo.py cir     # Analyze CIR structure")

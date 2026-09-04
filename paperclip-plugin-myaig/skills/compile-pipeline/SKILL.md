---
name: Compile my-AIG Pipeline
description: Execute the my-AIG data pipeline compiler engine to build PySpark ETL pipelines from JSON lineages.
---

# Compile my-AIG Pipeline

Use this skill when you need to run the `my-AIG` compiler to generate and execute a PySpark data pipeline from a lineage configuration.

## Requirements

You must use the `run_command` tool to execute the python compiler script.
You MUST be in the `C:\tt-ai-stack\01_projects\my-AIG\codebase` directory when running the command.

## Command Syntax

```bash
python main.py \
  --lineage <path_to_lineage.json> \
  --raw-data <path_to_raw_data.json> \
  --contract-module <python_module_path> \
  --envelope-model <PydanticClassName>
```

## Arguments Explained

*   `--lineage`: The relative path to the lineage configuration JSON file (e.g. `src/examples/web_analytics/lineage.json`)
*   `--raw-data`: The relative path to the raw dataset JSON file.
*   `--contract-module`: The Python module path for the Pydantic schema (e.g., `src.examples.web_analytics.contracts` using dots).
*   `--envelope-model`: The exact class name of the Pydantic model (e.g., `WebTraffic`).

## Error Handling Best Practices

1. If the command fails with an error (like `Pydantic validation error` or `File Not Found`), read the error trace carefully.
2. Fix the corresponding JSON lineage, data, or contract module using your file writing tools.
3. Rerun the command until it successfully completes Phase 1 and Phase 2.

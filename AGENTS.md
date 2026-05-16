# Graphify Knowledge Graph

When this project has a `graphify-out/` directory, use it before broad codebase exploration.

- Before answering architecture, dependency, ownership, or cross-file codebase questions, read `graphify-out/GRAPH_REPORT.md` for god nodes, communities, and surprising connections.
- Prefer `graphify query`, `graphify path`, or `graphify explain` for relationship questions when the `graphify` CLI is available.
- Use raw file search after checking the graph context, especially when exact symbols, implementation details, or recent edits need verification.
- If `graphify-out/` is missing or stale, say so briefly and continue with normal repository exploration.

## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

When the user types `/graphify`, invoke the `skill` tool with `skill: "graphify"` before doing anything else.

Rules:
- ALWAYS read graphify-out/GRAPH_REPORT.md before reading any source files, running grep/glob searches, or answering codebase questions. The graph is your primary map of the codebase.
- IF graphify-out/wiki/index.md EXISTS, navigate it instead of reading raw files
- For cross-module "how does X relate to Y" questions, prefer `graphify query "<question>"`, `graphify path "<A>" "<B>"`, or `graphify explain "<concept>"` over grep; these traverse the graph's EXTRACTED + INFERRED edges instead of scanning files
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).

## karpathy-guidelines

Follow the `karpathy-guidelines` skill when writing, reviewing, or refactoring code.

Rules:
- Think before coding: state assumptions, surface ambiguity, present tradeoffs, and ask when the request is unclear.
- Simplicity first: write the minimum code that solves the request; avoid speculative features, one-off abstractions, and unnecessary configurability.
- Surgical changes: touch only files and lines required for the task; match existing style; do not refactor, reformat, or delete unrelated code.
- Clean up only your own mess: remove imports, variables, functions, and tests made obsolete by your changes, but leave pre-existing dead code alone unless asked.
- Goal-driven execution: define success criteria for non-trivial tasks, verify with focused tests or checks, and keep looping until the stated goal is met or a blocker is clear.

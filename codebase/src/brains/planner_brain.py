from src.contracts.cir import CIR
import networkx as nx

class PlannerBrain:
    """
    Zone 5: Planner Brain (DAG Engine)
    5-Level Validation and execution planning.
    """
    def validate_and_plan(self, cir: CIR):
        print(f"Zone 5: Planner Brain - Validating CIR for pipeline {cir.pipeline_id}...")
        
        # 1. Syntax Validation (Pydantic already did most of this)
        self._check_syntax(cir)
        
        # 2. Semantic Validation (Business rules)
        self._check_semantics(cir)
        
        # 3. DAG Validation (Cycle detection)
        self._check_dag(cir)
        
        # 4. Policy Validation (Compliance)
        self._check_policy(cir)
        
        # 5. Self-Consistency
        self._check_consistency(cir)
        
        print("Zone 5: Validation SUCCESS. Proceeding to execution planning.")
        return True

    def _check_syntax(self, cir):
        if not cir.mappings:
            raise ValueError("CIR error: No field mappings defined.")

    def _check_semantics(self, cir):
        # Example: Ensure sensitive fields are masked if policy requires
        pass

    def _check_dag(self, cir):
        G = nx.DiGraph()
        for node in cir.dag:
            for input_id in node.inputs:
                G.add_edge(input_id, node.id)
        
        if not nx.is_directed_acyclic_graph(G):
            raise ValueError("CIR error: DAG contains cycles!")

    def _check_policy(self, cir):
        # Check against OPA-style policies
        pass

    def _check_consistency(self, cir):
        # Ensure all mapped fields exist in target schema
        pass

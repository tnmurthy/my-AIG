<mxfile host="app.diagrams.net">
  <diagram name="Three Brains Model">
    <mxGraphModel dx="1200" dy="800" grid="1" gridSize="10">
      <root>
        <mxCell id="0"/>
        <mxCell id="1" parent="0"/>

        <!-- TITLE -->
        <mxCell id="title" value="THREE BRAINS MODEL — Build & Runtime Mapping"
          style="text;html=1;fontSize=20;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="300" y="20" width="500" height="40" as="geometry"/>
        </mxCell>

        <!-- MENTAL CONCEPT -->
        <mxCell id="mental" value="1. MENTAL CONCEPT"
          style="rounded=1;whiteSpace=wrap;html=1;fillColor=#f5f5f5;strokeColor=#999;"
          vertex="1" parent="1">
          <mxGeometry x="50" y="80" width="1000" height="180" as="geometry"/>
        </mxCell>

        <!-- AI Brain -->
        <mxCell id="ai" value="AI Brain&#xa;- Understands intent&#xa;- GPT + RAG&#xa;- Generates CIR&#xa;(Design-time ONLY)"
          style="rounded=1;fillColor=#dae8fc;"
          vertex="1" parent="1">
          <mxGeometry x="80" y="120" width="280" height="120" as="geometry"/>
        </mxCell>

        <!-- Planner Brain -->
        <mxCell id="planner" value="Planner Brain&#xa;- Validates CIR&#xa;- Builds DAG&#xa;- Optimizes&#xa;(Design-time ONLY)"
          style="rounded=1;fillColor=#d5e8d4;"
          vertex="1" parent="1">
          <mxGeometry x="410" y="120" width="280" height="120" as="geometry"/>
        </mxCell>

        <!-- Execution Brain -->
        <mxCell id="exec" value="Execution Brain&#xa;- Templates (Jinja2)&#xa;- Generates PySpark/Terraform&#xa;- Deterministic output"
          style="rounded=1;fillColor=#ffe6cc;"
          vertex="1" parent="1">
          <mxGeometry x="740" y="120" width="280" height="120" as="geometry"/>
        </mxCell>

        <!-- BUILD TIME -->
        <mxCell id="build" value="2. BUILD-TIME IMPLEMENTATION (9 ZONES)"
          style="rounded=1;whiteSpace=wrap;html=1;fillColor=#f8f8f8;strokeColor=#999;"
          vertex="1" parent="1">
          <mxGeometry x="50" y="300" width="1000" height="350" as="geometry"/>
        </mxCell>

        <!-- AI Zones -->
        <mxCell id="aiZones" value="AI BRAIN ZONES&#xa;Zone 1: Input + Guardrails&#xa;Zone 2: Interpretation&#xa;Zone 3: CIR Output"
          style="rounded=1;fillColor=#dae8fc;"
          vertex="1" parent="1">
          <mxGeometry x="80" y="340" width="280" height="250" as="geometry"/>
        </mxCell>

        <!-- Planner Zones -->
        <mxCell id="plannerZones" value="PLANNER BRAIN ZONES&#xa;Zone 4: Validation + Policies&#xa;Zone 5: DAG Planning&#xa;Human Review Gate"
          style="rounded=1;fillColor=#d5e8d4;"
          vertex="1" parent="1">
          <mxGeometry x="410" y="340" width="280" height="250" as="geometry"/>
        </mxCell>

        <!-- Execution Zones -->
        <mxCell id="execZones" value="EXECUTION BRAIN ZONES&#xa;Zone 6: Code Generation&#xa;Zone 7: Pre-Deploy Validation&#xa;Zone 8: CI/CD Deployment&#xa;Zone 9: Observability + Feedback"
          style="rounded=1;fillColor=#ffe6cc;"
          vertex="1" parent="1">
          <mxGeometry x="740" y="340" width="280" height="250" as="geometry"/>
        </mxCell>

        <!-- RUNTIME -->
        <mxCell id="runtime" value="3. RUNTIME — ZERO AI (ONLY EXECUTION RUNS)&#xa;&#xa;✔ PySpark runs in Databricks&#xa;✔ Infra via Terraform&#xa;✔ Deterministic pipelines&#xa;&#xa;✘ No AI Brain&#xa;✘ No Planner Brain&#xa;✘ No runtime planning"
          style="rounded=1;fillColor=#f8cecc;strokeColor=#b85450;"
          vertex="1" parent="1">
          <mxGeometry x="200" y="700" width="700" height="160" as="geometry"/>
        </mxCell>

        <!-- ARROWS -->
        <mxCell id="arrow1" style="edgeStyle=orthogonalEdgeStyle;endArrow=block;"
          edge="1" parent="1" source="mental" target="build">
          <mxGeometry relative="1" as="geometry"/>
        </mxCell>

        <mxCell id="arrow2" style="edgeStyle=orthogonalEdgeStyle;endArrow=block;"
          edge="1" parent="1" source="build" target="runtime">
          <mxGeometry relative="1" as="geometry"/>
        </mxCell>

      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
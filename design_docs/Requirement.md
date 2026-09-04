
* ✅ Full structure (Phase 1 + Phase 2)
* ✅ Proper layout guidance
* ✅ Exact icon system (matching your reference image)
* ✅ Clear visual hierarchy + flow
* ✅ Ready for PPT / Figma / Mermaid translation

---

# 📊 AI Data Pipeline — Infographic Architecture (Markdown)

---

## 🧭 SLIDE LAYOUT (16:9)

```id="layout"
┌──────────────────────────────────────────────────────────────┐
│                 PHASE 1 — BUILD-TIME (BLUE)                 │
│  [Inputs] → [Panels] → [Processing] → [Deployment]          │
├──────────── dashed divider + feedback loop ────────────────┤
│                 PHASE 2 — RUN-TIME (GREEN)                 │
│  [Sources] → [Stages] → [Medallion] → [Consumption]        │
└──────────────────────────────────────────────────────────────┘
```

---

# 🎨 DESIGN SYSTEM

## Layout

* Two horizontal sections (top/bottom)
* Each section in **rounded container**
* Left → right flow
* Equal spacing across panels

## Colors

* Phase 1 → Light Blue
* Phase 2 → Green / Teal
* Outputs → Light Yellow / Orange

## Shapes

* Rounded rectangles
* Light borders or dashed panels
* Minimal shadow

## Typography

* Font: Segoe UI / Calibri
* Titles: Bold
* Body: concise bullets

---

# 🎯 ICON SYSTEM (CRITICAL)

## Icon Types (DO NOT MIX RANDOMLY)

| Type          | Usage      | Style            |
| ------------- | ---------- | ---------------- |
| Azure Icons   | Infra      | Colored official |
| Tech Logos    | Processing | Branded          |
| Outline Icons | Concepts   | Minimal line     |

---

# 🔷 PHASE 1 — BUILD-TIME (Design & Deployment)

## ⬅️ USERS (Outline Icons)

```id="users"
👥 Operators
→ 🌐 Web UI

👨‍💻 Developers
→ VS Code
```

---

## ⚙️ API & CI/CD

```id="api"
☁️ API Layer
⚙️ Azure Pipelines
```

---

## ➡️ PANEL 1 — PIPELINE CONFIGURATION

```id="config"
📄 JSON

• Pipeline definitions  
• Schema mapping  
• Transformation rules  
• Data contracts  
• Quality rules  
• Scheduling info  
```

✔ Icon: Document `{}` (outline)

---

## ➡️ PANEL 2 — FRAMEWORK ENGINE

```id="framework"
🐍 Python
🔥 Spark

• Validate configuration  
• Apply business logic  
• Code generation  
• Template-based jobs  
```

✔ MUST use:

* Python logo
* Apache Spark logo

---

## ➡️ PANEL 3 — GENERATED ARTIFACTS

```id="artifacts"
📄 + ⚙️

• Databricks job definitions  
• Notebooks / scripts  
• Libraries / functions  
• Job parameters  
• Cluster configurations  
```

✔ Icons:

* Document + Gear (outline)

---

## ➡️ OUTPUT — DEPLOYMENT TARGET

```id="deployment"
🔺 Azure Databricks

(Jobs Registered)
```

✔ MUST use Databricks icon

---

## 🔁 FEEDBACK LOOP

```id="feedback-phase1"
Deployment → Pipeline Configuration
```

* Use dashed curved arrow
* Label: **Feedback / Iteration**

---

# 🟩 PHASE 2 — RUN-TIME (Execution & Data Flow)

## ⬅️ DATA SOURCES

```id="sources"
📡 Streaming → Azure Event Hubs
🏭 Batch → Azure Data Factory
🔗 APIs → External Systems
```

✔ MUST use:

* Event Hubs icon
* Data Factory icon

---

# 🧱 PROCESSING LAYERS (HORIZONTAL BANDS)

---

## 🟢 STAGING (Landing Zone)

```id="staging"
📄 JSON

🐍 Python + 🔥 Spark

Databricks Ingestion Jobs
```

• Raw ingestion
• Schema enforcement
• Streaming / batch ingestion

---

## 🔵 STANDARDIZATION

```id="standardization"
🔥 Spark SQL
🔺 Delta Lake

Databricks Transformation Jobs
```

• Data cleansing
• Validation
• Transformation
• Enrichment

✔ MUST use:

* Spark logo
* Delta Lake logo

---

## 🟣 SERVING

```id="serving"
📊 Aggregation

Databricks Aggregation Jobs
```

• Aggregation
• Curation
• Analytics-ready data

---

# 🪙 MEDALLION ARCHITECTURE

```id="medallion"
🥉 Bronze → 🥈 Silver → 🥇 Gold
```

| Layer  | Description  |
| ------ | ------------ |
| Bronze | Raw data     |
| Silver | Cleaned data |
| Gold   | Curated data |

---

# ➡️ OUTPUT — CONSUMPTION

```id="consumption"
📊 Power BI / Analytics
👥 Business Users / Stakeholders
```

✔ MUST use:

* Power BI icon
* Users icon

---

# 🔁 CROSS-PHASE FEEDBACK

```id="feedback-phase2"
Runtime Insights → Build-Time Improvements
```

* Dashed arrow between sections
* Represents:

  * Data quality feedback
  * Pipeline optimization

---

# 🎨 VISUAL RULES (FINAL CHECKLIST)

## Layout

* Left → right alignment
* Equal spacing between panels
* Clear grouping

## Icons

* Azure = official icons
* Spark/Python = logos
* Concepts = outline icons

## Arrows

* Thin connectors
* Consistent direction
* Dashed for feedback

## Spacing

* Generous whitespace
* No overcrowding

---

# 🧠 FINAL RESULT

This design will produce a diagram that is:

* ✅ Architecturally accurate (based on HTML)
* ✅ Visually aligned with your reference image 
* ✅ Executive presentation ready
* ✅ Clean, modern, and easy to scan

---

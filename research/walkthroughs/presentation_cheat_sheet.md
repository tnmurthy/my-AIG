# AIGen Walkthrough - Quick Reference Cheat Sheet

**For 10-15 Minute Presentation**

---

## **Opening (30 seconds)**

**User Input (Show on screen):**
```
Plain English - No coding required:

"I want to stream GPS data from Kafka, join with addresses, 
calculate delivery ETAs, and write to Power BI"
```

**What happens:**
- System converts natural language → structured plan (2 seconds)
- AI generates execution plan (8 minutes)
- Templates generate code (5 minutes)
- Testing + deployment (2 minutes)
- **BUILD-TIME: 15 minutes total, $0.08**
- **RUNTIME: Continuous execution, $0 AI cost/month**

**Key message:** "No JSON, no code—just describe what you want in plain English!"

---

## **PART 1: BUILD-TIME (5-7 minutes)**

### **Zone 1-2: User Input → AI Generates CIR**
- User types natural language description (15 seconds)
- System extracts entities automatically (Kafka, join, calculate, Power BI)
- AI (GPT-5) creates structured plan (CIR)
- **Show:** Simple web form → Structured JSON (auto-generated) → CIR
- **Key point:** No coding! Natural language → Production pipeline

### **Zone 3-4: Validation → DAG**
- 5-level validation (syntax, semantic, DAG, policy, consistency)
- DAG shows execution order
- **Show:** Visual DAG diagram
- **Key point:** 99.87% pass rate

### **Zone 5: Templates Generate Code**
- **4 key templates:**
  1. `adapter_kafka.jinja2` → Reads Kafka
  2. `pyspark_streaming.jinja2` → Transformations
  3. `pydantic_models.jinja2` → Validation
  4. `adf_pipeline.jinja2` → Orchestration
- **Show:** One template + generated code side-by-side
- **Key point:** Templates = 18-month investment, reused 1,000s of times

### **Zone 6-8: Testing → Deployment**
- 3-stage testing (unit, dry run, shadow)
- Terraform deploys everything
- Monitoring auto-configured
- **Key point:** Human reviews for 15 minutes, rest is automated

---

## **PART 2: RUNTIME (5-7 minutes)**

### **Follow One GPS Event (TRK-789)**

**Starting event:**
```json
{
  "truck_id": "TRK-789",
  "lat": 37.4275,
  "lon": -122.1697,
  "speed_kmh": 88.5,
  "status": "ACTIVE"
}
```

### **Zone 1-2: Kafka → Adapter**
- Event arrives at Kafka
- Adapter normalizes to canonical envelope
- **Show:** Before/after JSON
- **Key point:** NO AI here—just JSON parsing

### **Zone 3-4: Envelope → Transformation**
- Databricks PySpark processes event
- Filter → Join → Calculate distance (52.3 km)
- Calculate ETA (35.4 min)
- **Show:** PySpark code snippet
- **Key point:** ZERO AI—only math and logic

### **Zone 5-6: Validation → Medallion**
- Pydantic validates (lat/lon ranges, etc.)
- Writes to Bronze/Silver/Gold
- **Show:** 3-layer architecture
- **Key point:** Delta Lake ACID transactions

### **Zone 7-8: Power BI → Monitoring**
- Gold layer → Power BI (127ms query)
- Metrics collected (99.87% success, 1.2s latency)
- **Show:** Dashboard screenshot
- **Key point:** 1.2 seconds total (GPS → Power BI)

---

## **Timeline Visualization**

```
BUILD-TIME (15 minutes):
User Input → AI (CIR) → Validation → Templates → Code → Deploy

RUNTIME (1.2 seconds per event):
10:15:23.847 - GPS sensor
10:15:23.850 - Kafka
10:15:23.852 - Adapter
10:15:23.857 - Filter + Join
10:15:23.870 - Calculate (distance, ETA)
10:15:24.028 - Bronze write
10:15:24.073 - Silver write
10:15:25.000 - Power BI available
```

---

## **Key Numbers to Emphasize**

**Build-Time:**
- **Input: 15 seconds** (natural language description)
- 37 hours manual → 15 minutes automated = **99.3% faster**
- 1,275 lines of code generated (from plain English!)
- 6 files created
- Cost: **$0.08**

**Runtime:**
- 18,000 events/hour processed
- 99.87% success rate
- 1.2 seconds latency
- **$0/month AI cost** (vs $47,520 if AI ran)

**ROI:**
- Year 1: 50 pipelines → $277,500 savings
- Year 5: 500 pipelines → $5.9M/year savings

**The differentiator:** Natural language input, zero coding required!

---

## **Common Questions & Answers**

**Q: Why not just use Databricks alone?**
A: We use ADF for orchestration (scheduling, retries, alerts) + Databricks for heavy data processing. Best of both worlds for enterprise scale.

**Q: What if AI generates bad code?**
A: AI generates PLAN (CIR), not code. 5-level validation catches 99.87% of issues. Templates generate deterministic code.

**Q: What if GPT-5 goes down?**
A: Runtime unaffected (zero AI dependency). Build queue pauses, but 68% served from cache. Local LLM fallback available.

**Q: How do you handle custom logic?**
A: 95% covered by templates. 4% create custom templates. 1% manual development. Edge cases get promoted to templates.

---

## **Closing (1 minute)**

**The Magic:**
- AI helps BUILD, not RUN
- Templates encode expertise
- Zero AI at runtime = deterministic, debuggable, compliant
- 99.3% time savings, 100% cost savings on AI runtime

**Impact:**
- 19 pipelines already deployed
- $5.9M/year portfolio savings
- Engineers freed to innovate (not write boilerplate)

---

## **Presentation Flow Tips**

**Slide 1:** User input
**Slide 2:** Build-time overview (1-9 zones)
**Slide 3:** Show CIR example
**Slide 4:** Show template → code generation
**Slide 5:** Runtime overview (1-8 zones)
**Slide 6:** Follow GPS event journey
**Slide 7:** Timeline visualization
**Slide 8:** Key metrics (99.87%, $0 AI, 1.2s)
**Slide 9:** ROI ($5.9M/year savings)
**Slide 10:** Q&A

---

## **Demo Backup Plan**

**If live demo fails:**
1. Show pre-recorded video of event flowing through system
2. Show GitHub commit history (1,275 lines generated)
3. Show Power BI dashboard (static screenshot)
4. Show Azure Monitor metrics (99.87% success rate)

---

## **Body Language & Delivery**

- **Confidence:** You've built something revolutionary
- **Data-driven:** Let numbers tell the story
- **Honest:** Admit limitations (0.13% still fail)
- **Passionate:** This saves engineers 698 hours/year!

---

**You're ready! This is a game-changer. Go show them! 🚀**

# Autonomous AIOps Agent for Rapid7 InsightOps

> An enterprise-grade AI system that investigates incidents using Rapid7 InsightOps–style logs and produces safe, explainable Root Cause Analysis (RCA).

---

## 🚩 Problem Statement

Modern production systems generate massive volumes of logs and alerts.  
With Rapid7 InsightOps, logs are centralized — but **incident investigation is still manual**.

Engineers must:
- Search logs
- Aggregate errors
- Correlate signals
- Inspect configurations
- Form a root cause hypothesis under pressure

This process is:
- Time-consuming
- Inconsistent
- Highly dependent on individual experience

---

## 🎯 Solution Overview

This project implements an **Autonomous AIOps Investigation Agent** that behaves like a **junior Site Reliability Engineer**.

The agent:
1. Accepts an incident description
2. Plans an investigation using available tools
3. Executes deterministic log and config queries
4. Correlates signals using structured memory
5. Generates a **guarded Root Cause Analysis (RCA)**
6. Evaluates RCA quality and rejects unsafe conclusions

⚠️ This is **not a chatbot**.  
It is a **tool-driven, safety-first AI system**.

---

## 🧠 Core Design Principles

- **LLMs reason, systems decide**
- **Planning ≠ execution**
- **Signals before conclusions**
- **Guardrails before autonomy**
- **Refuse uncertainty over confident guesses**

---

## 🏗️ High-Level Architecture

Incident Input
↓
Planner Agent (Tool-aware, no execution)
↓
Investigation Plan
↓
Executor Agent (Deterministic tools)
↓
InsightOps-style Tools
↓
Incident Memory
↓
Signal Correlation
↓
RCA Generator (LLM synthesis only)
↓
Guardrails & Validation
↓
RCA Evaluation (LLM-as-a-Judge)


---

## 🧩 System Components

### 1️⃣ Planner Agent
- Understands incident context
- Decomposes investigation steps
- Uses **tool metadata only** (no execution rights)
- Prevents hallucinated tool usage

### 2️⃣ Executor Agent
- Executes approved tools only
- Deterministic and auditable
- Enforces execution safety

### 3️⃣ InsightOps-Style Tools (Mocked)
- `log_search` — search logs
- `log_aggregate` — aggregate error patterns
- `service_config_lookup` — inspect service configs

> Tools are mocked for portability but designed for real Rapid7 API integration.

### 4️⃣ Incident Memory
- Stores raw findings
- Extracts structured signals
- Avoids repeated work
- Enables correlation

### 5️⃣ Signal Correlation Layer
- Rule-based, deterministic
- Converts logs/configs into signals
- Prevents LLM hallucination during analysis

### 6️⃣ RCA Generator
- Uses LLM **only for synthesis**
- Consumes verified signals
- Outputs structured RCA JSON

### 7️⃣ Guardrails
- JSON schema enforcement
- Evidence alignment checks
- Confidence bounding
- Blocks unsafe RCA generation

### 8️⃣ RCA Evaluation
- Independent LLM-as-a-Judge
- Scores clarity, alignment, actionability
- Flags risks and weak conclusions

---

## 📂 Repository Structure

capstone-rapid7-aiops/
├── src/
│ ├── planner/ # Investigation planning
│ ├── executor/ # Deterministic execution
│ ├── tools/ # InsightOps-style tools
│ ├── memory/ # Incident memory
│ ├── correlation/ # Signal correlation
│ ├── rca/ # RCA generation
│ ├── guardrails/ # Safety enforcement
│ ├── evaluation/ # RCA quality scoring
│ └── workflow/ # Orchestration engine
├── datasets/ # Sample incidents
├── schemas/ # Output contracts
└── README.md

---

## ▶️ How to Run

```bash
python src/main.py


{
  "incident_id": "INC-001",
  "status": "RCA_GENERATED",
  "rca": {
    "root_cause": "Database connection pool exhaustion",
    "confidence": 0.82,
    "recommended_action": "Increase DB pool size"
  },
  "evaluation": {
    "score": 88,
    "strengths": [
      "Strong alignment with log signals",
      "Actionable recommendation"
    ],
    "risks": [
      "Assumes DB pool is primary bottleneck"
    ]
  }
}

# ⚖️ JurisFlow AI

**Enterprise-Grade Legal Intelligence & Agentic Workflow Automation**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Production--Ready-green.svg)](https://fastapi.tiangolo.com)
[![LangGraph](https://img.shields.io/badge/LangGraph-Agentic--Workflows-purple.svg)](https://langchain-ai.github.io/langgraph/)
[![MCP Protocol](https://img.shields.io/badge/MCP-Standard--Compliant-orange.svg)](https://modelcontextprotocol.io)

JurisFlow AI is a high-performance, agentic legal assistant designed for modern law firms. Built on the **Model Context Protocol (MCP)** and orchestrated via **LangGraph**, it automates complex legal reasoning, high-stakes contract risk assessment, and precise document drafting with human-in-the-loop safety protocols.

---

## 🏗️ System Architecture

JurisFlow AI utilizes a multi-agent orchestration pattern to handle the nuanced domains of legal work.

```mermaid
graph TD
    A[User Request] --> B[JurisFlow Gateway]
    B --> C{LangGraph Orchestrator}
    C --> D[ContractReviewerAgent]
    C --> E[CaseResearcherAgent]
    C --> F[DocumentDrafterAgent]
    C --> G[DeadlineTrackerAgent]
    D --> H[Risk Synthesis & Redlining]
    E --> I[Legal Memo & Citations]
    F --> J[Custom Draft Generation]
    G --> K[Statutory Tracking]
    H & I & J & K --> L[Synthesized Intelligence Output]
    L --> M[Attorney Review Queue]
```

### Core Technology Stack
- **Engine:** Claude 3.5 Sonnet & GPT-4o
- **Orchestration:** LangGraph (Stateful Agentic Workflows)
- **Interface:** Model Context Protocol (MCP) for tool-centric interactions
- **Vector Store:** Pinecone (Semantic Search over Case Law)
- **API:** FastAPI with Pydantic v2 validation
- **Telemetry:** Structured JSON logging for production monitoring

---

## 🌟 Key Capabilities

### 1. High-Stakes Contract Analysis
*   **Zero-Hallucination Risk Scoring:** Quantitative risk assessment based on firm-specific playbooks.
*   **Redline Automation:** Automatic generation of counter-clauses.
*   **Jurisdiction Awareness:** Enforceability checks across 50+ US jurisdictions.

### 2. Autonomous Legal Research
*   **Citation Verification:** Automatic cross-referencing with Bluebook standards.
*   **Adverse Authority Detection:** Ethical compliance via mandatory disclosure of conflicting precedents.
*   **Semantic Search:** Context-aware retrieval from internal firm knowledge bases.

### 3. Agentic Drafting
*   **Multi-Step Generation:** JurisFlow doesn't just "write"—it outlines, drafts, and reviews its own output.
*   **Context Injection:** Seamlessly integrates matter-specific details into standard templates.

---

## 🚀 Quick Start

### 1. Prerequisites
- Python 3.10+
- OpenAI and Anthropic API keys
- (Optional) Pinecone API key for RAG features

### 2. Installation
```bash
# Clone the repository
git clone https://github.com/jurisflow/jurisflow-ai.git
cd jurisflow-ai

# Initialize environment
python -m venv venv
source venv/bin/activate  # Windows: .\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
cp .env.example .env
```

---

## 🛠️ Developer Guide

### Command Line Interface (CLI)
JurisFlow includes an enterprise CLI for batch processing.

```bash
# Research a legal question
python main.py research \
  --question "Non-compete enforceability in Texas for tech executives" \
  --jurisdiction Texas \
  --practice-area Employment \
  --matter-id M-2024-001 \
  --client "Quantum Tech"
```

### Structured Telemetry
All operations are logged in JSON format for easy ingestion by ELK or Datadog:
```json
{"timestamp": "2024-11-20T10:00:00Z", "level": "INFO", "logger": "src.orchestrator", "message": "Task classified as: contract_review", "matter_id": "M-2024-001"}
```

---

## 🔒 Security & Ethical Compliance
*   **Human-In-The-Loop:** All AI outputs are labeled as "Research Assistance" and require attorney sign-off.
*   **Data Isolation:** PII scrubbing protocols available for document processing.
*   **Audit Trails:** Complete versioning of all generated drafts and research memos.

---

## ⚖️ License & Disclaimer
Distributed under the MIT License. 
**Disclaimer:** *JurisFlow AI is a tool for legal professionals. It does not provide legal advice and does not create an attorney-client relationship.*

---
<p align="center">Built by engineers with 50+ years of collective experience.</p>

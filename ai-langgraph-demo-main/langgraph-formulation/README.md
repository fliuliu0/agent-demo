#  Formulation Agent - Python LangGraph Demo

## Purpose
Demonstrate LangGraph + LangSmith Studio for Patsnap's formulation agent migration from CrewAI to LangGraph.

## Quick Start

### 1. Install Dependencies
pip install -r requirements.txt

### 2. Setup Environment
Create `.env` file:
LANGSMITH_API_KEY=lsv2_pt_your_key_here
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=formulation-agent

Get LangSmith API key from: https://smith.langchain.com

### 3. Run with LangGraph Studio
langgraph dev

Open Studio UI: https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024

### 4. Test the Agent

In Studio UI:
1. Enter query: "Create SPF 50 sunscreen"
2. Click "Run"
3. Watch nodes execute in real-time
4. Click any node to inspect state

## Workflow
Strategy → Retrieve → Extract → Generate

- **Strategy**: Analyze query, generate research directions
- **Retrieve**: Find relevant patents
- **Extract**: Extract formulations from patents
- **Generate**: Create optimized recommendations

## Files

- `src/agent.py` - Main LangGraph workflow
- `src/state.py` - State definition
- `src/nodes/` - Individual node implementations
- `src/tools/mock_tools.py` - Mock tool calls
- `api/main.py` - FastAPI REST API
- `langgraph.json` - LangGraph CLI config

## API Endpoints

### FastAPI Server
cd api
python main.py

- `POST /formulation/generate` - Generate formulation
- `POST /formulation/iterate` - Iterate on feedback
- `GET /health` - Health check

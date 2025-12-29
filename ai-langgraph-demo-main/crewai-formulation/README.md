# CrewAI Formulation Agent

CrewAI-based implementation of the Formulation Agent for comparison with LangGraph.

## Features

- **Sequential Crew Process**: 4 specialized agents working sequentially
- **YAML Configuration**: Agents and tasks defined in config files
- **Mock Tools**: Simulates Materials Team APIs
- **FastAPI Integration**: REST API for integration testing

## Installation
cd crewai-formulation

## Install dependencies
pip install -r requirements.txt

## Set up environment
OPENAI_API_KEY=add OPENAI_API_KEY

## Usage

### Run the Crew
python src/crewai_formulation/main.py

### Run the API
python api.py
API runs on http://localhost:8001
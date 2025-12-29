from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from src.agent import graph
from src.tools.mock_tools import mock_iterator_tool

app = FastAPI(
    title="Formulation Agent API",
    description="LangGraph-powered formulation generation service",
    version="1.0.0"
)


class FormulationRequest(BaseModel):
    query: str


class IteratorRequest(BaseModel):
    input_text: str


@app.get("/")
def root():
    return {
        "service": "Formulation Agent",
        "status": "running",
        "version": "1.0.0"
    }


@app.post("/formulation/generate")
def generate_formulation(request: FormulationRequest):
    """
    Generate formulation based on user query
    """
    try:
        initial_state = {
            "query": request.query,
            "iteration_count": 0,
            "messages": []
        }
        
        # Invoke the graph
        result = graph.invoke(initial_state)
        
        return {
            "query": request.query,
            "strategies": result.get("strategies"),
            "references": result.get("references"),
            "formulations": result.get("formulations"),
            "generated_formulations": result.get("generated_formulations"),
            "messages": result.get("messages")
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/formulation/iterate")
def iterate_formulation(request: IteratorRequest):
    """
    Iterate on formulation based on user feedback
    """
    try:
        result = mock_iterator_tool(request.input_text)
        
        return {
            "formulations": result["formulations"],
            "enable_novelty_check": result["enable_novelty_check"],
            "status": result["status"],
            "iteration_count": 1
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from crewai_formulation.crew import FormulationCrew

app = FastAPI(
    title="CrewAI Formulation Agent API",
    description="CrewAI-powered formulation generation service",
    version="1.0.0"
)


class FormulationRequest(BaseModel):
    product: str


class RefinementRequest(BaseModel):
    feedback: str
    previous_result: Optional[dict] = None


@app.get("/")
def root():
    return {
        "service": "CrewAI Formulation Agent",
        "framework": "CrewAI",
        "status": "running",
        "version": "1.0.0"
    }


@app.post("/formulation/generate")
def generate_formulation(request: FormulationRequest):
    """Generate formulation using CrewAI"""
    try:
        inputs = {'product': request.product}
        result = FormulationCrew().crew().kickoff(inputs=inputs)
        
        return {
            "product": request.product,
            "result": str(result),
            "framework": "CrewAI"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
def health_check():
    return {"status": "healthy", "framework": "CrewAI"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)

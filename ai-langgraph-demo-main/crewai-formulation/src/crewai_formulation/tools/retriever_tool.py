"""Patent Retrieval Tool - Mock Implementation"""
from crewai.tools import BaseTool
from typing import Type, List
from pydantic import BaseModel, Field
import time
import json


class RetrieverToolInput(BaseModel):
    """Input schema for RetrieverTool"""
    queries: List[str] = Field(..., description="List of search queries for patent retrieval")


class RetrieverTool(BaseTool):
    name: str = "Patent Retrieval Tool"
    description: str = "Retrieves relevant patent formulations from database"
    args_schema: Type[BaseModel] = RetrieverToolInput

    def _run(self, queries: List[str]) -> str:
        """Execute patent retrieval"""
        time.sleep(1.0)
        
        result = {
            "references": [
                {
                    "TITLE": "High SPF Zinc Oxide Formulation",
                    "CONTENT": "A sunscreen composition comprising 15-25% zinc oxide with silica dispersant...",
                    "APD": "2024-01-15",
                    "PBD": "2023-06-20"
                },
                {
                    "TITLE": "Water-Resistant Sunscreen Film Former",
                    "CONTENT": "A water-resistant sunscreen comprising acrylate polymer and zinc oxide...",
                    "APD": "2023-11-10",
                    "PBD": "2023-03-15"
                },
                {
                    "TITLE": "Natural Mineral Sunscreen Base",
                    "CONTENT": "An eco-friendly sunscreen with plant-based emulsifiers and mineral filters...",
                    "APD": "2024-03-22",
                    "PBD": "2023-09-10"
                }
            ]
        }
    
        return json.dumps(result, indent=2)

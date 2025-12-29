"""Formulation Iterator Tool - Mock Implementation"""
from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field
import time


class IteratorToolInput(BaseModel):
    """Input schema for IteratorTool"""
    feedback: str = Field(..., description="User feedback for formulation refinement")
    previous_formulations: list = Field(default=[], description="Previous generated formulations")


class IteratorTool(BaseTool):
    name: str = "Formulation Iterator Tool"
    description: str = "Refines formulations based on user feedback"
    args_schema: Type[BaseModel] = IteratorToolInput

    def _run(self, feedback: str, previous_formulations: list = None) -> dict:
        """Execute formulation iteration"""
        time.sleep(0.6)
        
        return {
            "formulations": [
                {
                    "strategy_index": 1,
                    "dimension": "User Feedback Iteration",
                    "formulation_1": {
                        "solution_id": "ITER-001",
                        "ingredient_list": [
                            {
                                "ingredient": "Zinc Oxide",
                                "content": [22.0, 28.0],
                                "function": "Enhanced UV protection",
                                "is_ingredient_inferred": False,
                                "is_content_inferred": True
                            },
                            {
                                "ingredient": "Acrylate Copolymer",
                                "content": [2.0, 4.0],
                                "function": "Water resistance enhancer",
                                "is_ingredient_inferred": True,
                                "is_content_inferred": True
                            },
                            {
                                "ingredient": "Silica",
                                "content": [3.0, 5.0],
                                "function": "Dispersing agent",
                                "is_ingredient_inferred": False,
                                "is_content_inferred": False
                            }
                        ],
                        "solution_type": "Enhanced Cream",
                        "score": 9.5,
                        "explanation": [
                            f"Applied user feedback: {feedback}",
                            "Increased zinc oxide for better UV protection",
                            "Added acrylate copolymer for water resistance",
                            "Optimized silica dispersion"
                        ],
                        "status": "Improved",
                        "reference_solution_ids": ["GEN-001", "US20240012345A1"]
                    },
                    "formulation_2": {
                        "solution_id": "ITER-002",
                        "ingredient_list": [
                            {
                                "ingredient": "Zinc Oxide",
                                "content": [20.0, 25.0],
                                "function": "UV filter",
                                "is_ingredient_inferred": False,
                                "is_content_inferred": False
                            },
                            {
                                "ingredient": "Titanium Dioxide",
                                "content": [8.0, 12.0],
                                "function": "Secondary UV filter",
                                "is_ingredient_inferred": False,
                                "is_content_inferred": True
                            },
                            {
                                "ingredient": "Polyglyceryl-3 Diisostearate",
                                "content": [1.0, 2.0],
                                "function": "Film former",
                                "is_ingredient_inferred": True,
                                "is_content_inferred": True
                            }
                        ],
                        "solution_type": "Lightweight Lotion",
                        "score": 9.3,
                        "explanation": [
                            "Alternative approach to user feedback",
                            "Dual mineral protection system",
                            "Lighter texture with film former"
                        ],
                        "status": "Innovation",
                        "reference_solution_ids": ["GEN-002", "EP3456789B1"]
                    }
                }
            ],
            "enable_novelty_check": True,
            "status": "completed"
        }

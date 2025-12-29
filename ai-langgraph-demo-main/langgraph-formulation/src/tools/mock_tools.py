"""
Mock implementations of Materials Team tools
Replace with actual API calls in production
"""
import time
from typing import Dict, List, Any


def mock_strategy_tool(query: str) -> Dict[str, Any]:
    """Mock Strategy Analysis Tool"""
    time.sleep(0.5)
    
    return {
        "strategies": [
            {
                "additional_property_1": "Mineral Optimization",
                "additional_property_2": "Maximize zinc oxide dispersion",
                "additional_property_3": "Silica, dimethicone",
                "additional_property_4": "High SPF with minimal white cast"
            },
            {
                "additional_property_1": "Water-Resistant Film Formation",
                "additional_property_2": "Create durable protective layer",
                "additional_property_3": "Polymers, film formers",
                "additional_property_4": "Enhanced water resistance and longevity"
            },
            {
                "additional_property_1": "Clean Label Design",
                "additional_property_2": "Natural ingredients only",
                "additional_property_3": "Glycerin, natural oils, plant extracts",
                "additional_property_4": "Consumer appeal, eco-friendly"
            }
        ],
        "search_queries": [
            "zinc oxide sunscreen formulation",
            "water resistant SPF 50",
            "natural biodegradable sunscreen ingredients"
        ],
        "status": "completed"
    }


def mock_retriever_tool(queries: List[str]) -> Dict[str, Any]:
    """Mock Patent Retriever Tool"""
    time.sleep(1.0) 
    
    return {
        "references": [
            {
                "TITLE": "High SPF Zinc Oxide Formulation",
                "CONTENT": "A sunscreen composition comprising 15-25% zinc oxide...",
                "APD": "2024-01-15",
                "PBD": "2023-06-20",
            },
            {
                "TITLE": "Water-Resistant Sunscreen Film Former",
                "CONTENT": "A water-resistant sunscreen comprising acrylate polymer...",
                "APD": "2023-11-10",
                "PBD": "2023-03-15",
            },
            {
                "TITLE": "Natural Mineral Sunscreen Base",
                "CONTENT": "An eco-friendly sunscreen with plant-based emulsifiers...",
                "APD": "2024-03-22",
                "PBD": "2023-09-10",
            }
        ]
    }


def mock_extractor_tool(references: List[dict]) -> Dict[str, Any]:
    """Mock Formulation Extractor Tool"""
    time.sleep(0.8)
    
    return {
        "formulations": [
            {
                "dimension": "Mineral Optimization",
                "formulations": [
                    {
                        "solution_type": "Cream",
                        "solution_id": "FORM-001",
                        "title": "High SPF Mineral Sunscreen",
                        "ingredients": [
                            {
                                "ingredient": "Zinc Oxide",
                                "content": [15.0, 25.0],
                                "function": "UV filter"
                            },
                            {
                                "ingredient": "Titanium Dioxide",
                                "content": [5.0, 10.0],
                                "function": "UV filter"
                            },
                            {
                                "ingredient": "Silica",
                                "content": [2.0, 5.0],
                                "function": "Dispersing agent"
                            }
                        ]
                    }
                ]
            },
            {
                "dimension": "Water-Resistant Film Formation",
                "formulations": [
                    {
                        "solution_type": "Lotion",
                        "solution_id": "FORM-002",
                        "title": "Water-Resistant SPF 50",
                        "ingredients": [
                            {
                                "ingredient": "Zinc Oxide",
                                "content": [15.0, 25.0],
                                "function": "UV filter"
                            },
                            {
                                "ingredient": "Acrylate Copolymer",
                                "content": [1.0, 3.0],
                                "function": "Film former"
                            }
                        ]
                    }
                ]
            }
        ]
    }


def mock_generator_tool(strategies: List[dict], formulations: List[dict]) -> Dict[str, Any]:
    """Mock Formulation Generator Tool"""
    time.sleep(1.2)
    
    return {
        "generated_formulations": [
            {
                "strategy_index": 1,
                "dimension": "Mineral Optimization",
                "formulation_1": {
                    "solution_id": "GEN-001",
                    "solution_type": "Cream",
                    "ingredient_list": [
                        {
                            "ingredient": "Zinc Oxide",
                            "content": [20.0, 25.0],
                            "function": "Primary UV filter",
                            "is_ingredient_inferred": False,
                            "is_content_inferred": False
                        },
                        {
                            "ingredient": "Silica",
                            "content": [3.0, 5.0],
                            "function": "Dispersing agent",
                            "is_ingredient_inferred": False,
                            "is_content_inferred": True
                        }
                    ],
                    "score": 9.2,
                    "status": "Improved",
                    "explanation": [
                        "Optimized zinc oxide for SPF 50+",
                        "Enhanced dispersion with silica",
                        "Reduced white cast"
                    ],
                    "reference_solution_ids": [
                        "US20230123456A1", 
                        "US20240123456A1"  
                    ]
                },
                "formulation_2": {
                    "solution_id": "GEN-002",
                    "solution_type": "Lotion",
                    "ingredient_list": [
                        {
                            "ingredient": "Zinc Oxide",
                            "content": [18.0, 22.0],
                            "function": "UV filter",
                            "is_ingredient_inferred": False,
                            "is_content_inferred": False
                        },
                        {
                            "ingredient": "Titanium Dioxide",
                            "content": [6.0, 9.0],
                            "function": "Secondary UV filter",
                            "is_ingredient_inferred": False,
                            "is_content_inferred": False
                        }
                    ],
                    "score": 8.8,
                    "status": "Innovation",
                    "explanation": [
                        "Dual mineral protection",
                        "Lighter texture for daily use"
                    ],
                    "reference_solution_ids": [
                        "US20230123456A2", 
                        "US20240123456A2"  
                    ]
                }
            }
        ],
        "enable_novelty_check": True,
        "status": "completed"
    }


def mock_iterator_tool(input_text: str) -> Dict[str, Any]:
    """
    Mock Iterator Tool - matches Materials Team specification
    
    Input: Text describing desired changes
    Output: Same format as Generator (formulations array with comparisons)
    """
    import time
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
                        f"Applied user feedback: {input_text}",
                        "Increased zinc oxide for better UV protection",
                        "Added acrylate copolymer for water resistance",
                        "Optimized silica dispersion"
                    ],
                    "status": "Improved",  # "Improved" or "Innovation"
                    "reference_solution_ids": [
                        "GEN-001",  # Original formulation
                        "US20240012345A1"  # Patent reference
                    ]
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
                    "reference_solution_ids": [
                        "GEN-002",
                        "EP3456789B1"
                    ]
                }
            }
        ],
        "enable_novelty_check": True,
        "status": "completed"
    }


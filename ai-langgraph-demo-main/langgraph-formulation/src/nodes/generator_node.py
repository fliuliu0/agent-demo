from typing import Dict, Any
from src.state import FormulationState
from src.tools.mock_tools import mock_generator_tool


def generator_node(state: FormulationState) -> Dict[str, Any]:
    """
    Step 4: Generate optimized formulation recommendations
    """
    strategies = state.get("strategies", [])
    formulations = state.get("formulations", [])
    
    print(f"Generator Node: Generating recommendations")
    
    result = mock_generator_tool(strategies, formulations)
    
    return {
        "generated_formulations": result["generated_formulations"],
        "messages": [f"Generated {len(result['generated_formulations'])} optimized formulations"]
    }

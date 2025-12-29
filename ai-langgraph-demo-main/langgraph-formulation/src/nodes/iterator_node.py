# src/nodes/iterator_node.py

from typing import Dict, Any
from src.state import FormulationState
from src.tools.mock_tools import mock_iterator_tool


def iterator_node(state: FormulationState) -> Dict[str, Any]:
    """
    Step 5: Apply user feedback to refine formulation
    """
    input_text = state.get("user_feedback", "")
    
    if not input_text:
        return {
            "messages": ["No feedback provided"],
            "iteration_count": state.get("iteration_count", 0)
        }
    
    print(f"Iterator Node: Processing feedback: '{input_text}'")
    
    result = mock_iterator_tool(input_text)
    
    return {
        "generated_formulations": result["formulations"],
        "iteration_count": state.get("iteration_count", 0) + 1,
        "messages": [f"Iteration completed: {input_text}"]
    }

from typing import Dict, Any
from src.state import FormulationState
from src.tools.mock_tools import mock_strategy_tool

def strategy_node(state: FormulationState) -> Dict[str, Any]:
    """
    Step 1: Analyze query and generate formulation strategies
    """
    print(f"Strategy Node: Analyzing query: {state['query']}")
    
    result = mock_strategy_tool(state["query"])
    
    return {
        "strategies": result["strategies"],
        "search_queries": result["search_queries"],
        "strategy_status": result["status"],
        "messages": [f"Generated {len(result['strategies'])} strategies"]
    }


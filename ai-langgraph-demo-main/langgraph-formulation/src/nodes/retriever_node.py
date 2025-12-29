from typing import Dict, Any
from src.state import FormulationState
from src.tools.mock_tools import mock_retriever_tool


def retriever_node(state: FormulationState) -> Dict[str, Any]:
    """
    Step 2: Retrieve relevant patents based on search queries
    """
    queries = state.get("search_queries", [])
    print(f"Retriever Node: Searching patents for {len(queries)} queries")
    
    # Call retriever tool
    result = mock_retriever_tool(queries)
    
    return {
        "references": result["references"],
        "messages": [f"Retrieved {len(result['references'])} patent references"]
    }

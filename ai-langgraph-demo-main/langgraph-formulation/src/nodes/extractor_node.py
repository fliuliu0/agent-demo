from typing import Dict, Any
from src.state import FormulationState
from src.tools.mock_tools import mock_extractor_tool


def extractor_node(state: FormulationState) -> Dict[str, Any]:
    """
    Step 3: Extract formulations from retrieved patents
    """
    references = state.get("references", [])
    print(f"Extractor Node: Extracting formulations from {len(references)} patents")
    
    result = mock_extractor_tool(references)
    
    total_formulations = sum(
        len(dim["formulations"]) 
        for dim in result["formulations"]
    )
    
    return {
        "formulations": result["formulations"],
        "messages": [f"Extracted {total_formulations} formulations"]
    }

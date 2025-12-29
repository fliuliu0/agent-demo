from typing import TypedDict, List, Optional, Dict, Any
from typing_extensions import Annotated
from langgraph.graph.message import add_messages


class FormulationState(TypedDict):
    """State for the Formulation Agent workflow"""
    
    # User input
    query: str
    user_feedback: Optional[str]
    
    # Node outputs
    strategies: Optional[List[Dict[str, Any]]]
    search_queries: Optional[List[str]]
    references: Optional[List[Dict[str, Any]]]
    formulations: Optional[List[Dict[str, Any]]]
    generated_formulations: Optional[List[Dict[str, Any]]]
    
    # Metadata
    messages: Annotated[list, add_messages]
    strategy_status: Optional[str]
    
    # Iterator state
    iteration_count: int
    max_iterations: int
    enable_novelty_check: Optional[bool]

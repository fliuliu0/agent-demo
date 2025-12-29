import os
import sys
from langgraph.graph import StateGraph, START, END
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.state import FormulationState
from src.nodes.strategy_node import strategy_node
from src.nodes.retriever_node import retriever_node
from src.nodes.extractor_node import extractor_node
from src.nodes.generator_node import generator_node
from src.nodes.iterator_node import iterator_node  


def should_iterate(state: FormulationState) -> str:
    """
    Conditional logic: iterate if user provided feedback
    """
    feedback = state.get("user_feedback", "")
    iteration_count = state.get("iteration_count", 0)
    max_iterations = state.get("max_iterations", 3)
    
    if feedback and iteration_count < max_iterations:
        return "iterate"
    
    return "end"


def create_formulation_graph():
    """
    5-node formulation workflow with conditional iteration:
    Strategy → Retrieve → Extract → Generate → [Iterator?] → END
    """
    
    workflow = StateGraph(FormulationState)
    
    workflow.add_node("strategy", strategy_node)
    workflow.add_node("retrieve", retriever_node)
    workflow.add_node("extract", extractor_node)
    workflow.add_node("generate", generator_node)
    workflow.add_node("iterate", iterator_node)
    
    workflow.add_edge(START, "strategy")
    workflow.add_edge("strategy", "retrieve")
    workflow.add_edge("retrieve", "extract")
    workflow.add_edge("extract", "generate")
    
    # Conditional edge for iteration
    workflow.add_conditional_edges(
        "generate",
        should_iterate, 
        {
            "iterate": "iterate", 
            "end": END
        }
    )
    
    workflow.add_edge("iterate", END)
    
    return workflow.compile()


graph = create_formulation_graph()

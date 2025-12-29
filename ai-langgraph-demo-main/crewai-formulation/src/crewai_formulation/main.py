#!/usr/bin/env python
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from crewai_formulation.crew import FormulationCrew


def run(product: str, feedback: str = None):
    """
    Run the formulation crew
    
    Args:
        product: Product description
        feedback: Optional user feedback for iteration
    """
    inputs = {
        'product': product,
        'feedback': feedback or "No feedback provided"
    }
    
    print("🚀 Starting Formulation Crew...")
    print(f"📝 Product: {inputs['product']}")
    if feedback:
        print(f"💬 Feedback: {inputs['feedback']}")
    print()
    
    result = FormulationCrew().crew().kickoff(inputs=inputs)
    
    print("\n✅ Formulation Complete!")
    print(f"📊 Result: {result}")
    
    return result


if __name__ == "__main__":
    # Test without feedback 
    run(product="SPF 50 Water-Resistant Sunscreen")
    
    # Test with feedback 
    # run(
    #     product="SPF 50 Water-Resistant Sunscreen",
    #     feedback="Make it more water-resistant and increase SPF"
    # )

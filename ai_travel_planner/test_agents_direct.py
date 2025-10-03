#!/usr/bin/env python3
"""
Test AI agents directly without API quota issues
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from backend.crew import TravelCrew
from backend.mock_llm import MockLLM

def test_agents():
    """Test the AI agents directly"""
    print("🤖 Testing AI Agents...")
    
    try:
        # Test MockLLM directly
        print("\n1. Testing MockLLM...")
        mock_llm = MockLLM()
        
        # Test different agent tasks
        test_messages = [
            {"role": "user", "content": "BUDGET BREAKDOWN TASK: Create a budget for a 7-day trip to Paris with $2000 budget"}
        ]
        
        response = mock_llm.call(test_messages)
        print(f"✅ MockLLM Response: {response[:100]}...")
        
        # Test TravelCrew initialization
        print("\n2. Testing TravelCrew initialization...")
        crew = TravelCrew()
        print("✅ TravelCrew initialized successfully")
        
        # Test crew execution
        print("\n3. Testing crew execution...")
        result = crew.crew.kickoff(inputs={
            "destination": "Paris",
            "duration": 7,
            "budget": 2000,
            "preferences": ["cultural", "food"],
            "travel_dates": "2024-01-01 to 2024-01-07"
        })
        
        print(f"✅ Crew execution successful!")
        print(f"Result type: {type(result)}")
        print(f"Result content: {str(result)[:200]}...")
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing agents: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_agents()
    if success:
        print("\n🎉 All AI agents are working correctly!")
    else:
        print("\n❌ Some agents are not working properly.")

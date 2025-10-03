#!/usr/bin/env python3
"""
Comprehensive test script to verify all AI agents are working
"""
import sys
import os
import traceback

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

def test_individual_imports():
    """Test individual imports to isolate issues"""
    print("🧪 Testing Individual Imports...")
    
    tests = [
        ("crewai", "from crewai import Agent, Task, Crew, Process"),
        ("mock_llm", "from mock_llm import MockLLM"),
        ("gemini_llm", "from gemini_llm import GeminiLLM"),
        ("preference_agent", "from agents.preference_agent import PreferenceAgent"),
        ("itinerary_agent", "from agents.itinerary_agent import ItineraryAgent"),
        ("budget_agent", "from agents.budget_agent import BudgetAgent"),
        ("booking_agent", "from agents.booking_agent import BookingAgent"),
        ("crew", "from crew import TravelCrew"),
    ]
    
    results = {}
    for name, import_statement in tests:
        try:
            exec(import_statement)
            print(f"  ✅ {name} imported successfully")
            results[name] = True
        except Exception as e:
            print(f"  ❌ {name} import failed: {str(e)}")
            results[name] = False
    
    return results

def test_mock_llm():
    """Test MockLLM functionality"""
    print("\n🤖 Testing MockLLM...")
    try:
        from mock_llm import MockLLM
        
        mock_llm = MockLLM()
        
        # Test different types of messages
        test_messages = [
            [{"role": "user", "content": "Create a budget for my trip"}],
            [{"role": "user", "content": "Plan an itinerary for Paris"}],
            [{"role": "user", "content": "Analyze my travel preferences"}],
            [{"role": "user", "content": "Provide booking recommendations"}]
        ]
        
        for i, messages in enumerate(test_messages):
            response = mock_llm.call(messages)
            if response and len(response) > 10:
                print(f"  ✅ MockLLM test {i+1} passed - Response length: {len(response)}")
            else:
                print(f"  ❌ MockLLM test {i+1} failed - Empty or short response")
                return False
        
        return True
    except Exception as e:
        print(f"  ❌ MockLLM test failed: {str(e)}")
        return False

def test_agents():
    """Test individual agents"""
    print("\n👥 Testing Individual Agents...")
    
    try:
        from agents.preference_agent import PreferenceAgent
        from agents.itinerary_agent import ItineraryAgent
        from agents.budget_agent import BudgetAgent
        from agents.booking_agent import BookingAgent
        
        # Test PreferenceAgent
        print("  Testing PreferenceAgent...")
        pref_agent = PreferenceAgent()
        if hasattr(pref_agent, 'agent') and hasattr(pref_agent, 'create_task'):
            print("    ✅ PreferenceAgent initialized successfully")
        else:
            print("    ❌ PreferenceAgent missing required attributes")
            return False
        
        # Test ItineraryAgent
        print("  Testing ItineraryAgent...")
        itin_agent = ItineraryAgent()
        if hasattr(itin_agent, 'agent') and hasattr(itin_agent, 'create_task'):
            print("    ✅ ItineraryAgent initialized successfully")
        else:
            print("    ❌ ItineraryAgent missing required attributes")
            return False
        
        # Test BudgetAgent
        print("  Testing BudgetAgent...")
        budget_agent = BudgetAgent()
        if hasattr(budget_agent, 'agent') and hasattr(budget_agent, 'create_task'):
            print("    ✅ BudgetAgent initialized successfully")
        else:
            print("    ❌ BudgetAgent missing required attributes")
            return False
        
        # Test BookingAgent
        print("  Testing BookingAgent...")
        booking_agent = BookingAgent()
        if hasattr(booking_agent, 'agent') and hasattr(booking_agent, 'create_task'):
            print("    ✅ BookingAgent initialized successfully")
        else:
            print("    ❌ BookingAgent missing required attributes")
            return False
        
        return True
    except Exception as e:
        print(f"  ❌ Agent testing failed: {str(e)}")
        traceback.print_exc()
        return False

def test_crew():
    """Test TravelCrew coordination"""
    print("\n🚀 Testing TravelCrew...")
    try:
        from crew import TravelCrew
        
        # Initialize crew
        crew = TravelCrew()
        if hasattr(crew, 'preference_agent') and hasattr(crew, 'itinerary_agent') and \
           hasattr(crew, 'budget_agent') and hasattr(crew, 'booking_agent'):
            print("  ✅ TravelCrew initialized with all agents")
        else:
            print("  ❌ TravelCrew missing some agents")
            return False
        
        # Test task creation (without actually running the crew)
        try:
            task = crew.preference_agent.create_task("Paris", ["cultural", "food"])
            if task:
                print("  ✅ PreferenceAgent task creation works")
            else:
                print("  ❌ PreferenceAgent task creation failed")
                return False
        except Exception as e:
            print(f"  ❌ PreferenceAgent task creation failed: {str(e)}")
            return False
        
        return True
    except Exception as e:
        print(f"  ❌ TravelCrew testing failed: {str(e)}")
        traceback.print_exc()
        return False

def test_agent_tasks():
    """Test agent task creation and execution"""
    print("\n📋 Testing Agent Tasks...")
    try:
        from agents.preference_agent import PreferenceAgent
        from agents.itinerary_agent import ItineraryAgent
        from agents.budget_agent import BudgetAgent
        from agents.booking_agent import BookingAgent
        
        # Test task creation for each agent
        agents_to_test = [
            ("PreferenceAgent", PreferenceAgent(), lambda: PreferenceAgent().create_task("Tokyo", ["adventure", "culture"])),
            ("ItineraryAgent", ItineraryAgent(), lambda: ItineraryAgent().create_task("Tokyo", "5 days", "2024-06-01")),
            ("BudgetAgent", BudgetAgent(), lambda: BudgetAgent().create_task(5000)),
            ("BookingAgent", BookingAgent(), lambda: BookingAgent().create_task())
        ]
        
        for agent_name, agent_instance, task_creator in agents_to_test:
            try:
                task = task_creator()
                if task:
                    print(f"  ✅ {agent_name} task creation successful")
                else:
                    print(f"  ❌ {agent_name} task creation failed - returned None")
                    return False
            except Exception as e:
                print(f"  ❌ {agent_name} task creation failed: {str(e)}")
                return False
        
        return True
    except Exception as e:
        print(f"  ❌ Agent task testing failed: {str(e)}")
        traceback.print_exc()
        return False

def main():
    """Main test function"""
    print("🚀 AI Agents Comprehensive Test")
    print("=" * 50)
    
    # Test results
    results = {}
    
    # Test 1: Individual imports
    print("\n1️⃣ Testing Imports...")
    import_results = test_individual_imports()
    results['imports'] = all(import_results.values())
    
    # Test 2: MockLLM functionality
    print("\n2️⃣ Testing MockLLM...")
    results['mock_llm'] = test_mock_llm()
    
    # Test 3: Individual agents
    print("\n3️⃣ Testing Individual Agents...")
    results['agents'] = test_agents()
    
    # Test 4: Crew coordination
    print("\n4️⃣ Testing Crew Coordination...")
    results['crew'] = test_crew()
    
    # Test 5: Agent tasks
    print("\n5️⃣ Testing Agent Tasks...")
    results['tasks'] = test_agent_tasks()
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 TEST SUMMARY")
    print("=" * 50)
    
    for test_name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{test_name.upper()}: {status}")
    
    all_passed = all(results.values())
    
    if all_passed:
        print("\n🎉 ALL TESTS PASSED! All AI agents are working correctly.")
    else:
        print("\n⚠️  SOME TESTS FAILED! Check the output above for details.")
    
    print("\n" + "=" * 50)
    return all_passed

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

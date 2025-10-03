#!/usr/bin/env python3
"""
Test script to verify frontend-backend integration with Gemini LLM
"""
import requests
import json

def test_backend_api():
    """Test the backend API with Gemini LLM"""
    print("🧪 Testing Backend API with Gemini LLM...")
    
    # Test data
    test_data = {
        "destination": "Tokyo",
        "duration": 5,
        "budget": 3000,
        "preferences": ["cultural", "food"],
        "travel_dates": "2024-12-15 to 2024-12-20"
    }
    
    try:
        # Make API request
        response = requests.post("http://localhost:8000/plan-trip", json=test_data)
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Backend API is working!")
            print(f"📊 Response keys: {list(result.keys())}")
            
            # Check if we have Gemini LLM responses
            if 'itinerary' in result:
                itinerary = result['itinerary']
                if isinstance(itinerary, str) and len(itinerary) > 100:
                    print("✅ Gemini LLM is providing detailed responses!")
                    print(f"📝 Itinerary preview: {itinerary[:200]}...")
                else:
                    print("⚠️  Itinerary response seems short or not from Gemini LLM")
            
            if 'total_cost' in result:
                print(f"💰 Estimated cost: ${result['total_cost']}")
            
            if 'recommendations' in result:
                print(f"💡 Recommendations: {len(result['recommendations'])} items")
            
            return True
        else:
            print(f"❌ Backend API error: {response.status_code} - {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to backend API. Make sure it's running on port 8000")
        return False
    except Exception as e:
        print(f"❌ Error testing backend: {str(e)}")
        return False

def test_frontend_components():
    """Test if frontend components can be imported"""
    print("\n🧪 Testing Frontend Components...")
    
    try:
        import sys
        import os
        sys.path.append(os.path.join(os.path.dirname(__file__), 'frontend'))
        
        # Test importing the main app
        import app
        print("✅ Frontend app can be imported")
        
        # Test if the API_BASE_URL is configured
        api_url = app.API_BASE_URL
        print(f"🔗 API Base URL: {api_url}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing frontend: {str(e)}")
        return False

def main():
    """Main test function"""
    print("🚀 AI Travel Planner Integration Test")
    print("=" * 50)
    
    # Test backend
    backend_ok = test_backend_api()
    
    # Test frontend
    frontend_ok = test_frontend_components()
    
    print("\n📋 Test Results:")
    print(f"Backend API: {'✅ Working' if backend_ok else '❌ Failed'}")
    print(f"Frontend: {'✅ Working' if frontend_ok else '❌ Failed'}")
    
    if backend_ok and frontend_ok:
        print("\n🎉 Integration test passed! Frontend is ready to work with Gemini LLM backend.")
        print("\n🌐 Access your application:")
        print("   Frontend: http://localhost:8503 (when running)")
        print("   Backend API: http://localhost:8000")
    else:
        print("\n⚠️  Some tests failed. Check the errors above.")

if __name__ == "__main__":
    main()

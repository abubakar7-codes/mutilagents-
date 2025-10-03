#!/usr/bin/env python3
"""
Simple API test script
"""
import requests
import json

def test_api():
    test_data = {
        "destination": "Tokyo",
        "duration": 5,
        "budget": 3000,
        "preferences": ["cultural"],
        "travel_dates": "2024-12-15 to 2024-12-20"
    }
    
    try:
        response = requests.post("http://localhost:8000/plan-trip", json=test_data)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            result = response.json()
            print("✅ API is working!")
            print(f"Keys: {list(result.keys())}")
        else:
            print("❌ API Error")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_api()

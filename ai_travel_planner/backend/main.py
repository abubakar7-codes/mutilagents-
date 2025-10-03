from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import uvicorn
from dotenv import load_dotenv
import os
from crew import TravelCrew

# Load environment variables
load_dotenv()

app = FastAPI(title="AI Travel Planner API", version="1.0.0")

# CORS middleware for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TravelRequest(BaseModel):
    destination: str
    duration: int
    budget: float
    preferences: List[str]
    travel_dates: str

class TravelResponse(BaseModel):
    itinerary: str
    total_cost: float
    recommendations: List[str]

@app.get("/")
async def root():
    return {"message": "AI Travel Planner API is running!"}

@app.post("/plan-trip", response_model=TravelResponse)
async def plan_trip(request: TravelRequest):
    try:
        # Initialize the travel crew
        travel_crew = TravelCrew()
        
        # Create the travel plan
        result = travel_crew.kickoff(
            destination=request.destination,
            duration=request.duration,
            budget=request.budget,
            preferences=request.preferences,
            travel_dates=request.travel_dates
        )
        
        return TravelResponse(
            itinerary=result.get("itinerary", {}),
            total_cost=result.get("total_cost", 0.0),
            recommendations=result.get("recommendations", [])
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error planning trip: {str(e)}")

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.get("/test-simple")
async def test_simple():
    """Simple test endpoint without crew"""
    return {
        "message": "Simple test successful",
        "timestamp": "2024-01-01T00:00:00Z",
        "status": "working"
    }

@app.post("/test-crew")
async def test_crew():
    """Test crew without full trip planning"""
    try:
        from crew import TravelCrew
        crew = TravelCrew()
        return {"message": "Crew initialized successfully", "status": "working"}
    except Exception as e:
        return {"error": str(e), "status": "failed"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

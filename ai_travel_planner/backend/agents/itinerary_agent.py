from crewai import Agent, Task
from gemini_llm import GeminiLLM

class ItineraryAgent:
    def __init__(self):
        # Use custom Gemini LLM wrapper
        gemini_llm = GeminiLLM()
        
        self.agent = Agent(
            role='Itinerary Planner',
            goal='Create detailed day-by-day itineraries based on destination, duration, and preferences',
            backstory="""You are a professional travel itinerary planner with extensive knowledge 
            of global destinations. You specialize in creating optimized, realistic itineraries 
            that balance must-see attractions with local experiences and practical considerations.""",
            verbose=True,
            allow_delegation=False,
            llm=gemini_llm
        )
    
    def create_task(self, destination, duration, travel_dates):
        return Task(
            description=f"""
            ITINERARY PLANNING TASK:
            Create a detailed {duration}-day itinerary for {destination} starting on {travel_dates}.
            
            The itinerary should include:
            1. Day-by-day schedule with specific times
            2. Attractions and activities for each day
            3. Recommended restaurants and cafes
            4. Transportation between locations
            5. Estimated time for each activity
            6. Alternative options for bad weather
            7. Local tips and cultural considerations
            
            Make the itinerary realistic and enjoyable, considering travel time between locations.
            """,
            expected_output="A comprehensive day-by-day itinerary with specific activities, timings, and recommendations",
            agent=self.agent
        )

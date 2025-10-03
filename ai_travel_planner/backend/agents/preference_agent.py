from crewai import Agent, Task
from gemini_llm import GeminiLLM

class PreferenceAgent:
    def __init__(self):
        # Use custom Gemini LLM wrapper
        gemini_llm = GeminiLLM()
        
        self.agent = Agent(
            role='Travel Preference Analyzer',
            goal='Analyze user preferences and create a detailed preference profile for trip planning',
            backstory="""You are an expert travel consultant with 15 years of experience 
            in understanding different travel styles and preferences. You excel at translating 
            vague preferences into specific, actionable travel requirements.""",
            verbose=True,
            allow_delegation=False,
            llm=gemini_llm
        )
    
    def create_task(self, destination, preferences):
        return Task(
            description=f"""
            TRAVEL PREFERENCE ANALYSIS TASK:
            Analyze the user's travel preferences for a trip to {destination}.
            
            User Preferences: {', '.join(preferences)}
            
            Create a detailed preference profile including:
            1. Travel style (adventure, luxury, budget, cultural, etc.)
            2. Activity preferences (sightseeing, nightlife, nature, history, etc.)
            3. Accommodation preferences (hotel type, location, amenities)
            4. Food preferences (local cuisine, dietary restrictions, dining style)
            5. Transportation preferences (public transport, private, walking, etc.)
            
            Provide specific recommendations based on the destination and preferences.
            """,
            expected_output="A comprehensive preference profile with specific recommendations for the destination",
            agent=self.agent
        )

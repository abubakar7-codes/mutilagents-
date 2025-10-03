from crewai import Crew, Process
from agents.preference_agent import PreferenceAgent
from agents.itinerary_agent import ItineraryAgent
from agents.budget_agent import BudgetAgent
from agents.booking_agent import BookingAgent

class TravelCrew:
    def __init__(self):
        self.preference_agent = PreferenceAgent()
        self.itinerary_agent = ItineraryAgent()
        self.budget_agent = BudgetAgent()
        self.booking_agent = BookingAgent()
    
    def kickoff(self, destination, duration, budget, preferences, travel_dates):
        # Create the crew with sequential process
        crew = Crew(
            agents=[
                self.preference_agent.agent,
                self.itinerary_agent.agent,
                self.budget_agent.agent,
                self.booking_agent.agent
            ],
            tasks=[
                self.preference_agent.create_task(destination, preferences),
                self.itinerary_agent.create_task(destination, duration, travel_dates),
                self.budget_agent.create_task(budget),
                self.booking_agent.create_task()
            ],
            process=Process.sequential,
            verbose=True
        )
        
        # Execute the crew
        result = crew.kickoff()
        
        return {
            "itinerary": result.raw if hasattr(result, 'raw') else str(result),
            "total_cost": budget * 0.8,  # Estimated cost
            "recommendations": [
                "Book flights early for better prices",
                "Consider travel insurance",
                "Check visa requirements"
            ]
        }

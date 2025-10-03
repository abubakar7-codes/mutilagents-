from crewai import Agent, Task
from gemini_llm import GeminiLLM

class BookingAgent:
    def __init__(self):
        # Use custom Gemini LLM wrapper
        gemini_llm = GeminiLLM()
        
        self.agent = Agent(
            role='Booking Coordinator',
            goal='Provide booking recommendations and travel logistics information',
            backstory="""You are a travel booking specialist with extensive experience in 
            coordinating travel logistics. You know the best booking platforms, timing 
            strategies, and can provide practical booking advice for all aspects of travel.""",
            verbose=True,
            allow_delegation=False,
            llm=gemini_llm
        )
    
    def create_task(self):
        return Task(
            description="""
            BOOKING RECOMMENDATIONS TASK:
            Provide comprehensive booking recommendations and travel logistics information.
            
            Include:
            1. Best booking platforms for flights, hotels, and activities
            2. Optimal booking timing strategies
            3. Travel document requirements and preparation
            4. Travel insurance recommendations
            5. Local transportation booking options
            6. Restaurant reservation strategies
            7. Activity and attraction booking tips
            8. Emergency contact information
            9. Travel app recommendations
            10. Packing checklist and tips
            
            Focus on practical, actionable booking advice.
            """,
            expected_output="Comprehensive booking recommendations and travel logistics guide",
            agent=self.agent
        )

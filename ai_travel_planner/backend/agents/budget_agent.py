from crewai import Agent, Task
from gemini_llm import GeminiLLM

class BudgetAgent:
    def __init__(self):
        # Use custom Gemini LLM wrapper
        gemini_llm = GeminiLLM()
        
        self.agent = Agent(
            role='Budget Optimizer',
            goal='Create detailed budget breakdowns and cost optimization strategies for travel',
            backstory="""You are a financial travel expert who specializes in budget planning 
            and cost optimization for trips. You have deep knowledge of travel costs across 
            different destinations and know how to maximize value while staying within budget.""",
            verbose=True,
            allow_delegation=False,
            llm=gemini_llm
        )
    
    def create_task(self, budget):
        return Task(
            description=f"""
            BUDGET BREAKDOWN TASK:
            Create a detailed budget breakdown for a trip with a total budget of ${budget}.
            
            Include:
            1. Flight costs (estimated)
            2. Accommodation costs per night
            3. Daily food and dining budget
            4. Transportation costs (local)
            5. Activity and attraction costs
            6. Shopping and miscellaneous expenses
            7. Emergency fund allocation
            8. Money-saving tips and alternatives
            9. Currency exchange considerations
            
            Provide specific cost estimates and suggest ways to optimize the budget.
            """,
            expected_output="A comprehensive budget breakdown with cost estimates and optimization strategies",
            agent=self.agent
        )

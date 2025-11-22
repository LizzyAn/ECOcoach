from .base_agent import BaseAgent
from config.prompts import SYSTEM_PROMPTS
from src.tools.calculator_tool import EnergyCalculator

class EnergyAgent(BaseAgent):
    def __init__(self):
        super().__init__("EnergyAgent", SYSTEM_PROMPTS["energy"])
        self.calculator = EnergyCalculator()
    
    def process(self, user_input: str, context: dict = None) -> dict:
        response = self.generate_response(user_input, context)
        
        # Calculate potential savings
        savings = self.calculator.estimate_savings(
            household_size=context.get("household_size", 2) if context else 2
        )
        
        return {
            "agent": self.name,
            "response": response,
            "calculations": savings,
            "success": True
        }
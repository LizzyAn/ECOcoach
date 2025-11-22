from .base_agent import BaseAgent
from config.prompts import SYSTEM_PROMPTS
from src.tools.calculator_tool import TransportCalculator

class TransportAgent(BaseAgent):
    def __init__(self):
        super().__init__("TransportAgent", SYSTEM_PROMPTS["transport"])
        self.calculator = TransportCalculator()
    
    def process(self, user_input: str, context: dict = None) -> dict:
        response = self.generate_response(user_input, context)
        
        # Calculate transport emissions
        if context:
            emissions = self.calculator.calculate_emissions(
                mode=context.get("commute_type", "car"),
                distance=context.get("commute_distance", 10)
            )
        else:
            emissions = {"co2e_kg_per_week": 0}
        
        return {
            "agent": self.name,
            "response": response,
            "emissions": emissions,
            "success": True
        }
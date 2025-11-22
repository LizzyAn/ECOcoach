from .base_agent import BaseAgent
from config.prompts import SYSTEM_PROMPTS

class WasteAgent(BaseAgent):
    def __init__(self):
        super().__init__("WasteAgent", SYSTEM_PROMPTS["waste"])
    
    def process(self, user_input: str, context: dict = None) -> dict:
        response = self.generate_response(user_input, context)
        
        return {
            "agent": self.name,
            "response": response,
            "tips": self.get_waste_tips(),
            "success": True
        }
    
    def get_waste_tips(self) -> list:
        """Provide waste reduction tips"""
        return [
            "Start composting food scraps",
            "Use reusable containers for leftovers",
            "Repair items instead of replacing",
            "Donate unused items",
            "Choose products with minimal packaging"
        ]
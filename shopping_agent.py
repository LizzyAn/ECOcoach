from .base_agent import BaseAgent
from config.prompts import SYSTEM_PROMPTS

class ShoppingAgent(BaseAgent):
    def __init__(self):
        super().__init__("ShoppingAgent", SYSTEM_PROMPTS["shopping"])
    
    def process(self, user_input: str, context: dict = None) -> dict:
        response = self.generate_response(user_input, context)
        
        return {
            "agent": self.name,
            "response": response,
            "alternatives": self.suggest_alternatives(user_input),
            "success": True
        }
    
    def suggest_alternatives(self, product: str) -> list:
        """Suggest eco-friendly alternatives"""
        alternatives = {
            "plastic": ["Reusable bags", "Glass containers", "Bamboo products"],
            "paper": ["Digital alternatives", "Recycled paper", "Cloth towels"],
            "disposable": ["Reusable versions", "Durable items", "Refillable options"]
        }
        
        for key in alternatives:
            if key in product.lower():
                return alternatives[key]
        
        return ["Look for recycled content", "Choose durable items", "Buy local"]
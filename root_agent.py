from .base_agent import BaseAgent
from config.prompts import SYSTEM_PROMPTS

class RootAgent(BaseAgent):
    def __init__(self):
        super().__init__("RootAgent", SYSTEM_PROMPTS["root"])
        self.agent_keywords = {
            "energy": ["energy", "electricity", "power", "kwh", "bill", "appliance"],
            "transport": ["commute", "transport", "car", "drive", "public transit"],
            "meal": ["meal", "food", "recipe", "diet", "eat", "cook"],
            "shopping": ["shop", "buy", "product", "purchase", "store"],
            "waste": ["waste", "recycle", "trash", "garbage", "dispose"],
            "profile": ["profile", "setup", "preference", "household"]
        }
    
    def route_query(self, user_input: str) -> str:
        """Determine which agent should handle the query"""
        user_lower = user_input.lower()
        
        for agent_type, keywords in self.agent_keywords.items():
            if any(keyword in user_lower for keyword in keywords):
                return agent_type
        
        return "general"
    
    def process(self, user_input: str, context: dict = None) -> dict:
        agent_type = self.route_query(user_input)
        response = self.generate_response(user_input, context)
        
        return {
            "agent": self.name,
            "routed_to": agent_type,
            "response": response,
            "success": True
        }
from .base_agent import BaseAgent
from config.prompts import SYSTEM_PROMPTS

class ProfileAgent(BaseAgent):
    def __init__(self):
        super().__init__("ProfileAgent", SYSTEM_PROMPTS["profile"])
    
    def process(self, user_input: str, context: dict = None) -> dict:
        response = self.generate_response(user_input, context)
        
        return {
            "agent": self.name,
            "response": response,
            "action": "profile_update",
            "success": True
        }
    
    def create_profile(self, data: dict) -> dict:
        """Create user profile from input data"""
        profile = {
            "location": data.get("location", ""),
            "household_size": data.get("household_size", 1),
            "diet": data.get("diet", "omnivore"),
            "commute_type": data.get("commute_type", "car"),
            "commute_distance": data.get("commute_distance", 0)
        }
        return profile
from .base_agent import BaseAgent
from config.prompts import SYSTEM_PROMPTS

class MealPlannerAgent(BaseAgent):
    def __init__(self):
        super().__init__("MealPlannerAgent", SYSTEM_PROMPTS["meal_planner"])
    
    def process(self, user_input: str, context: dict = None) -> dict:
        response = self.generate_response(user_input, context)
        
        return {
            "agent": self.name,
            "response": response,
            "meal_plan": self.generate_weekly_plan(context),
            "success": True
        }
    
    def generate_weekly_plan(self, context: dict = None) -> dict:
        """Generate a simple weekly meal plan"""
        return {
            "monday": "Lentil curry with rice",
            "tuesday": "Vegetable stir-fry with tofu",
            "wednesday": "Chickpea pasta with tomato sauce",
            "thursday": "Black bean tacos",
            "friday": "Quinoa buddha bowl",
            "saturday": "Veggie burger with sweet potato fries",
            "sunday": "Mushroom risotto"
        }
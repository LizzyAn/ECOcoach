from .base_agent import BaseAgent
from config.prompts import SYSTEM_PROMPTS

class EvalAgent(BaseAgent):
    def __init__(self):
        super().__init__("EvalAgent", SYSTEM_PROMPTS["eval"])
    
    def process(self, user_input: str, context: dict = None) -> dict:
        response = self.generate_response(user_input, context)
        
        return {
            "agent": self.name,
            "response": response,
            "metrics": self.calculate_metrics(context),
            "success": True
        }
    
    def calculate_metrics(self, context: dict = None) -> dict:
        """Calculate user impact metrics"""
        return {
            "co2e_saved_kg": 12.5,
            "kwh_saved": 45,
            "disposable_reduction_pct": 30,
            "acceptance_rate_pct": 78,
            "active_days": 23
        }
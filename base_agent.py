import google.generativeai as genai
from config.settings import settings
from abc import ABC, abstractmethod

class BaseAgent(ABC):
    def __init__(self, name: str, system_prompt: str):
        self.name = name
        self.system_prompt = system_prompt
        genai.configure(api_key=settings.GOOGLE_API_KEY)
        self.model = genai.GenerativeModel('gemini-pro')
    
    def generate_response(self, user_input: str, context: dict = None) -> str:
        """Generate response using Gemini API"""
        try:
            prompt = f"{self.system_prompt}\n\nUser Query: {user_input}"
            if context:
                prompt += f"\n\nContext: {context}"
            
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error: {str(e)}"
    
    @abstractmethod
    def process(self, user_input: str, context: dict = None) -> dict:
        """Process user input and return structured response"""
        pass
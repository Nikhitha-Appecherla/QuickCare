"""
AI Engine module for QuickCare.
Integrates with Google Gemini API for AI-powered healthcare guidance.
"""

import logging
import json
from config import Config
import os
from dotenv import load_dotenv
load_dotenv()

try:
    import google.generativeai as genai
except ImportError:
    genai = None

logger = logging.getLogger(__name__)

class GeminiAIEngine:
    """
    Wrapper class for Google Gemini API integration.
    Provides methods for healthcare-related AI tasks.
    """
    
    def __init__(self):
        """Initialize the Gemini AI Engine."""
        if not genai:
            logger.warning("google-generativeai package not installed")
            self.model = None
            return
        
        try:
            genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
            self.model = genai.GenerativeModel('gemini-3.5-flash')
            logger.info("Gemini AI Engine initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize Gemini AI Engine: {e}")
            self.model = None
    
    def assess_urgency(self, symptoms: str) -> dict:
        """
        Assess the urgency level of reported symptoms.
        
        Args:
            symptoms (str): Description of symptoms reported by user
            
        Returns:
            dict: Contains urgency_level (1-5), reasoning, and recommendations
        """
        if not self.model:
            logger.warning("Gemini model not available, using fallback response")
            return self._fallback_urgency_assessment(symptoms)
        
        prompt = f"""
You are a medical triage AI assistant for QuickCare. Based on the following symptoms, 
assess the urgency level on a scale of 1-5 (1=minor, 5=critical emergency).

IMPORTANT: You are NOT a replacement for professional medical advice. 
Always recommend seeing a healthcare professional.

Symptoms reported: {symptoms}

Respond in JSON format:
{{
    "urgency_level": <1-5>,
    "reasoning": "<brief explanation>",
    "is_emergency": <true/false>,
    "recommendation": "<what to do next>"
}}

Only respond with valid JSON, no additional text.
"""
        
        try:
            logger.info(f"Calling Gemini API for urgency assessment")
            response = self.model.generate_content(prompt)
            
            # Parse response
            response_text = response.text.strip()
            result = json.loads(response_text)
            
            logger.info(f"Urgency assessment completed: Level {result.get('urgency_level')}")
            return result
            
        except Exception as e:
            logger.error(f"Error in AI urgency assessment: {e}")
            return self._fallback_urgency_assessment(symptoms)
    
    def recommend_departments(self, urgency_level: int, symptoms: str) -> dict:
        """
        Recommend appropriate medical departments based on symptoms and urgency.
        
        Args:
            urgency_level (int): Severity level (1-5) from urgency assessment
            symptoms (str): Description of symptoms
            
        Returns:
            dict: Contains recommended departments and specialties
        """
        if not self.model:
            logger.warning("Gemini model not available, using fallback response")
            return self._fallback_department_recommendation(symptoms)
        
        prompt = f"""
You are a medical guidance AI for QuickCare. Based on the urgency level and symptoms, 
recommend the most appropriate medical departments/specialists.

Urgency Level: {urgency_level}/5
Symptoms: {symptoms}

Respond in JSON format:
{{
    "primary_department": "<main department>",
    "secondary_departments": [<list of other relevant departments>],
    "specialist_type": "<recommended specialist>",
    "reasoning": "<why these departments>"
}}

Only respond with valid JSON, no additional text.
"""
        
        try:
            logger.info(f"Calling Gemini API for department recommendation")
            response = self.model.generate_content(prompt)
            
            response_text = response.text.strip()
            result = json.loads(response_text)
            
            logger.info(f"Department recommendation completed: {result.get('primary_department')}")
            return result
            
        except Exception as e:
            logger.error(f"Error in department recommendation: {e}")
            return self._fallback_department_recommendation(symptoms)
    
    def get_first_aid_guidance(self, condition: str) -> dict:
        """
        Generate basic first-aid guidance for a condition.
        
        Args:
            condition (str): Medical condition or symptom description
            
        Returns:
            dict: Contains first-aid steps and safety warnings
        """
        if not self.model:
            logger.warning("Gemini model not available, using fallback response")
            return self._fallback_first_aid_guidance(condition)
        
        prompt = f"""
Provide basic first-aid guidance for: {condition}

IMPORTANT: This is general guidance only. Always seek professional medical help.

Respond in JSON format:
{{
    "condition": "{condition}",
    "immediate_actions": [<list of immediate steps>],
    "do_not": [<list of what NOT to do>],
    "when_to_call_emergency": "<criteria for emergency call>",
    "warnings": "<important safety warnings>"
}}

Only respond with valid JSON, no additional text.
"""
        
        try:
            logger.info(f"Calling Gemini API for first-aid guidance: {condition}")
            response = self.model.generate_content(prompt)
            
            response_text = response.text.strip()
            result = json.loads(response_text)
            
            logger.info(f"First-aid guidance generated for: {condition}")
            return result
            
        except Exception as e:
            logger.error(f"Error in first-aid guidance: {e}")
            return self._fallback_first_aid_guidance(condition)
    
    # Fallback methods for when API is unavailable
    
    def _fallback_urgency_assessment(self, symptoms: str) -> dict:
        """Fallback urgency assessment when API is unavailable."""
        return {
            "urgency_level": 2,
            "reasoning": "Unable to connect to AI service. Please consult a healthcare professional for accurate assessment.",
            "is_emergency": False,
            "recommendation": "Please contact your doctor or visit a healthcare provider for proper evaluation."
        }
    
    def _fallback_department_recommendation(self, symptoms: str) -> dict:
        """Fallback department recommendation when API is unavailable."""
        return {
            "primary_department": "General Practice",
            "secondary_departments": ["Emergency Medicine"],
            "specialist_type": "General Practitioner",
            "reasoning": "Unable to connect to AI service. Please consult with your primary care physician."
        }
    
    def _fallback_first_aid_guidance(self, condition: str) -> dict:
        """Fallback first-aid guidance when API is unavailable."""
        return {
            "condition": condition,
            "immediate_actions": [
                "Ensure the person is in a safe environment",
                "Keep them calm and comfortable",
                "Do not move them if serious injury is suspected"
            ],
            "do_not": [
                "Do not attempt advanced medical procedures",
                "Do not ignore serious symptoms"
            ],
            "when_to_call_emergency": "Call emergency services for severe symptoms, difficulty breathing, or loss of consciousness",
            "warnings": "This is basic guidance. Always consult healthcare professionals for proper treatment."
        }


# Global AI engine instance
ai_engine = GeminiAIEngine()

def get_ai_engine():
    """Get the global AI engine instance."""
    return ai_engine

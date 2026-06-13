"""
Healthcare Logic module for QuickCare.
Core business logic for symptom assessment, department matching, and decision support.
"""

import logging
from typing import Dict, List, Any
from app.ai_engine import get_ai_engine
from app.data_handler import get_data_handler

logger = logging.getLogger(__name__)

class HealthcareAssessment:
    """Main class for healthcare assessment and decision support."""
    
    def __init__(self):
        """Initialize healthcare assessment components."""
        self.ai_engine = get_ai_engine()
        self.data_handler = get_data_handler()
        logger.info("HealthcareAssessment initialized")
    
    def comprehensive_assessment(self, symptoms: str) -> Dict[str, Any]:
        """
        Perform comprehensive healthcare assessment.
        Combines urgency assessment, department matching, first-aid guidance, and decision support.
        
        Args:
            symptoms (str): Description of symptoms reported by user
            
        Returns:
            Dict: Complete assessment including urgency, departments, guidance, and next steps
        """
        logger.info(f"Starting comprehensive assessment for symptoms: {symptoms[:50]}...")
        
        # Step 1: Assess urgency
        urgency_assessment = self.assess_urgency(symptoms)
        urgency_level = urgency_assessment.get('urgency_level', 2)
        
        # Step 2: Get department recommendations
        department_recommendation = self.recommend_departments(urgency_level, symptoms)
        
        # Step 3: Get first-aid guidance
        primary_condition = self._extract_primary_condition(symptoms)
        first_aid_guidance = self.get_first_aid_guidance(primary_condition)
        
        # Step 4: Compile decision support
        decision_support = self._compile_decision_support(
            urgency_assessment,
            department_recommendation,
            first_aid_guidance
        )
        
        # Compile complete assessment
        complete_assessment = {
            "urgency_assessment": urgency_assessment,
            "department_recommendation": department_recommendation,
            "first_aid_guidance": first_aid_guidance,
            "decision_support": decision_support,
            "disclaimer": self._get_medical_disclaimer()
        }
        
        # Log interaction
        self.data_handler.append_interaction({
            "symptoms": symptoms,
            "urgency_level": urgency_level,
            "assessment": complete_assessment
        })
        
        logger.info(f"Comprehensive assessment completed. Urgency level: {urgency_level}")
        return complete_assessment
    
    def assess_urgency(self, symptoms: str) -> Dict[str, Any]:
        """
        Assess the urgency level of reported symptoms.
        
        Args:
            symptoms (str): Description of symptoms
            
        Returns:
            Dict: Urgency assessment with level (1-5) and reasoning
        """
        logger.info("Assessing urgency...")
        urgency = self.ai_engine.assess_urgency(symptoms)
        
        # Ensure required fields exist
        if 'urgency_level' not in urgency:
            urgency['urgency_level'] = 2
        if 'reasoning' not in urgency:
            urgency['reasoning'] = "Unable to assess. Please consult a healthcare professional."
        if 'is_emergency' not in urgency:
            urgency['is_emergency'] = urgency.get('urgency_level', 0) >= 4
        
        return urgency
    
    def recommend_departments(self, urgency_level: int, symptoms: str) -> Dict[str, Any]:
        """
        Recommend appropriate medical departments based on symptoms and urgency.
        
        Args:
            urgency_level (int): Severity level (1-5)
            symptoms (str): Description of symptoms
            
        Returns:
            Dict: Recommended departments and specialties
        """
        logger.info(f"Recommending departments for urgency level {urgency_level}")
        recommendation = self.ai_engine.recommend_departments(urgency_level, symptoms)
        
        # Ensure required fields
        if 'primary_department' not in recommendation:
            recommendation['primary_department'] = "Emergency Medicine" if urgency_level >= 4 else "General Practice"
        if 'secondary_departments' not in recommendation:
            recommendation['secondary_departments'] = []
        if 'specialist_type' not in recommendation:
            recommendation['specialist_type'] = "General Practitioner"
        
        return recommendation
    
    def get_first_aid_guidance(self, condition: str) -> Dict[str, Any]:
        """
        Get first-aid guidance for a condition.
        First checks local knowledge base, then uses AI if not found.
        
        Args:
            condition (str): Medical condition
            
        Returns:
            Dict: First-aid steps and warnings
        """
        logger.info(f"Getting first-aid guidance for: {condition}")
        
        # Check local knowledge base first
        guides = self.data_handler.get_first_aid_guides()
        condition_key = condition.lower().replace(" ", "_").replace(",", "")
        
        if condition_key in guides:
            logger.info(f"Found local first-aid guide for: {condition}")
            return {
                "condition": condition,
                "source": "local",
                **guides[condition_key]
            }
        
        # Fall back to AI generation
        logger.info(f"Generating first-aid guidance via AI for: {condition}")
        guidance = self.ai_engine.get_first_aid_guidance(condition)
        guidance['source'] = 'ai'
        
        return guidance
    
    def _extract_primary_condition(self, symptoms: str) -> str:
        """
        Extract the primary condition from symptoms description.
        Simple heuristic: takes first few words or most important symptom.
        
        Args:
            symptoms (str): Symptoms description
            
        Returns:
            str: Primary condition/symptom
        """
        words = symptoms.split()
        # Take first 2-3 words as primary condition
        primary = " ".join(words[:3]) if words else "general_illness"
        return primary
    
    def _compile_decision_support(self, urgency: Dict, departments: Dict, first_aid: Dict) -> Dict[str, Any]:
        """
        Compile unified decision support from all components.
        
        Args:
            urgency (Dict): Urgency assessment
            departments (Dict): Department recommendations
            first_aid (Dict): First-aid guidance
            
        Returns:
            Dict: Unified decision support and next steps
        """
        urgency_level = urgency.get('urgency_level', 2)
        
        # Determine next steps based on urgency
        if urgency_level >= 4:
            next_steps = [
                "🚨 CALL EMERGENCY SERVICES (911/999/112) IMMEDIATELY",
                "Do not wait for appointments",
                f"Go to nearest Emergency Department - {departments.get('primary_department', 'Emergency Medicine')}",
                "Inform them about your symptoms"
            ]
            action_priority = "CRITICAL - SEEK EMERGENCY CARE NOW"
        elif urgency_level == 3:
            next_steps = [
                f"Visit urgent care or ER within 2-4 hours",
                f"Primary department: {departments.get('primary_department', 'General Practice')}",
                "Follow first-aid guidance provided",
                "Have insurance information ready"
            ]
            action_priority = "HIGH - SEEK URGENT CARE"
        else:
            next_steps = [
                f"Schedule appointment with: {departments.get('specialist_type', 'your doctor')}",
                "Follow first-aid guidance for symptom management",
                "Monitor symptoms for any changes",
                "Seek immediate care if condition worsens"
            ]
            action_priority = "MODERATE - SCHEDULE APPOINTMENT"
        
        return {
            "action_priority": action_priority,
            "recommended_action": next_steps,
            "primary_department": departments.get('primary_department'),
            "specialist_to_see": departments.get('specialist_type'),
            "emergency_warning_signs": self._get_emergency_warning_signs(urgency_level)
        }
    
    def _get_emergency_warning_signs(self, urgency_level: int) -> List[str]:
        """
        Get emergency warning signs to watch for.
        
        Args:
            urgency_level (int): Current urgency level
            
        Returns:
            List[str]: Warning signs that require emergency care
        """
        critical_signs = [
            "Loss of consciousness",
            "Difficulty breathing",
            "Chest pain or pressure",
            "Severe bleeding",
            "Poisoning or overdose",
            "Sudden vision loss",
            "Severe allergic reaction"
        ]
        
        if urgency_level >= 3:
            return critical_signs
        return critical_signs + ["Symptoms worsen suddenly", "New severe symptoms appear"]
    
    def _get_medical_disclaimer(self) -> str:
        """Get medical disclaimer text."""
        return (
            "⚠️ MEDICAL DISCLAIMER: This assessment is provided for informational purposes only and is NOT a "
            "substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of a "
            "qualified healthcare provider with any questions you may have regarding a medical condition. "
            "Never disregard professional medical advice or delay in seeking it because of something you have read here. "
            "In case of emergency, call your local emergency services immediately."
        )


# Global healthcare assessment instance
def get_healthcare_assessment() -> HealthcareAssessment:
    """Get healthcare assessment instance."""
    return HealthcareAssessment()

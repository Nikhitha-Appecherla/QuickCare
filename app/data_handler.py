"""
Data Handler module for QuickCare.
Handles JSON file I/O for medical data and user interactions.
"""

import json
import os
import logging
from datetime import datetime
from typing import Dict, List, Any

logger = logging.getLogger(__name__)

class DataHandler:
    """Handle reading and writing JSON data files."""
    
    def __init__(self):
        """Initialize DataHandler and ensure data directory exists."""
        from config import Config
        self.data_dir = Config.DATA_DIR
        self.medical_departments_file = Config.MEDICAL_DEPARTMENTS_FILE
        self.first_aid_guides_file = Config.FIRST_AID_GUIDES_FILE
        self.user_interactions_file = Config.USER_INTERACTIONS_FILE
        
        # Ensure data directory exists
        self._ensure_data_directory()
        self._initialize_data_files()
    
    def _ensure_data_directory(self):
        """Create data directory if it doesn't exist."""
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
            logger.info(f"Created data directory: {self.data_dir}")
    
    def _initialize_data_files(self):
        """Initialize data files if they don't exist."""
        if not os.path.exists(self.medical_departments_file):
            self._create_default_medical_departments()
        
        if not os.path.exists(self.first_aid_guides_file):
            self._create_default_first_aid_guides()
        
        if not os.path.exists(self.user_interactions_file):
            self._initialize_user_interactions()
    
    def load_json(self, filepath: str) -> Dict[str, Any]:
        """
        Load and parse a JSON file.
        
        Args:
            filepath (str): Path to JSON file
            
        Returns:
            Dict: Parsed JSON data, or empty dict if file not found
        """
        try:
            if not os.path.exists(filepath):
                logger.warning(f"File not found: {filepath}")
                return {}
            
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
                logger.info(f"Successfully loaded: {filepath}")
                return data
        except json.JSONDecodeError as e:
            logger.error(f"JSON decode error in {filepath}: {e}")
            return {}
        except Exception as e:
            logger.error(f"Error loading {filepath}: {e}")
            return {}
    
    def save_json(self, filepath: str, data: Dict[str, Any]):
        """
        Save data to a JSON file.
        
        Args:
            filepath (str): Path to JSON file
            data (Dict): Data to save
        """
        try:
            # Ensure directory exists
            os.makedirs(os.path.dirname(filepath), exist_ok=True)
            
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
                logger.info(f"Successfully saved: {filepath}")
        except Exception as e:
            logger.error(f"Error saving {filepath}: {e}")
    
    def get_medical_departments(self) -> Dict[str, List[str]]:
        """
        Get all medical departments organized by urgency level.
        
        Returns:
            Dict: Departments organized by urgency level
        """
        return self.load_json(self.medical_departments_file)
    
    def get_first_aid_guides(self) -> Dict[str, Dict[str, Any]]:
        """
        Get all first-aid guides.
        
        Returns:
            Dict: First-aid guides by condition
        """
        return self.load_json(self.first_aid_guides_file)
    
    def append_interaction(self, interaction_data: Dict[str, Any]) -> str:
        """
        Append a user interaction to the interactions log.
        
        Args:
            interaction_data (Dict): Interaction details
            
        Returns:
            str: Interaction ID
        """
        try:
            # Load existing interactions
            interactions = self.load_json(self.user_interactions_file)
            if not isinstance(interactions, dict):
                interactions = {"interactions": []}
            
            if "interactions" not in interactions:
                interactions["interactions"] = []
            
            # Generate interaction ID
            interaction_id = f"interaction_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            
            # Add timestamp and ID
            interaction_data['id'] = interaction_id
            interaction_data['timestamp'] = datetime.now().isoformat()
            
            # Append to interactions
            interactions["interactions"].append(interaction_data)
            
            # Save updated interactions
            self.save_json(self.user_interactions_file, interactions)
            
            logger.info(f"Interaction logged: {interaction_id}")
            return interaction_id
            
        except Exception as e:
            logger.error(f"Error appending interaction: {e}")
            return None
    
    def _create_default_medical_departments(self):
        """Create default medical departments file."""
        departments = {
            "critical": [
                "Emergency Medicine",
                "Intensive Care Unit (ICU)",
                "Trauma Surgery"
            ],
            "urgent": [
                "Cardiology",
                "Neurology",
                "Pulmonology",
                "Gastroenterology"
            ],
            "moderate": [
                "Orthopedics",
                "Dermatology",
                "Otolaryngology (ENT)",
                "Urology"
            ],
            "mild": [
                "General Practice",
                "Family Medicine",
                "Primary Care"
            ]
        }
        self.save_json(self.medical_departments_file, departments)
        logger.info(f"Created default medical departments file")
    
    def _create_default_first_aid_guides(self):
        """Create default first-aid guides file."""
        guides = {
            "headache": {
                "immediate_actions": [
                    "Move to a quiet, dark room",
                    "Rest and relax",
                    "Apply cold or warm compress to forehead"
                ],
                "do_not": ["Don't overuse pain medications"],
                "when_to_call_emergency": "If accompanied by fever, stiff neck, or vision changes"
            },
            "cuts_and_wounds": {
                "immediate_actions": [
                    "Stop the bleeding by applying pressure",
                    "Wash with clean water",
                    "Apply antibiotic ointment and bandage"
                ],
                "do_not": ["Don't leave deep wounds untreated"],
                "when_to_call_emergency": "If bleeding doesn't stop after 10 minutes or wound is deep"
            },
            "fever": {
                "immediate_actions": [
                    "Take temperature",
                    "Drink plenty of fluids",
                    "Rest in a cool environment"
                ],
                "do_not": ["Don't ignore high fevers (>103°F/39.4°C)"],
                "when_to_call_emergency": "If fever persists beyond 3 days or reaches 104°F/40°C"
            }
        }
        self.save_json(self.first_aid_guides_file, guides)
        logger.info(f"Created default first-aid guides file")
    
    def _initialize_user_interactions(self):
        """Initialize empty user interactions file."""
        interactions = {"interactions": []}
        self.save_json(self.user_interactions_file, interactions)
        logger.info(f"Initialized user interactions file")


# Global DataHandler instance
data_handler = DataHandler()

def get_data_handler():
    """Get the global DataHandler instance."""
    return data_handler

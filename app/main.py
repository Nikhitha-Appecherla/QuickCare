"""
Flask routes and main application endpoints for QuickCare.
Handles all HTTP requests and returns appropriate responses.
"""

from flask import Blueprint, render_template, request, jsonify, current_app
from app.healthcare_logic import get_healthcare_assessment
import logging

logger = logging.getLogger(__name__)

# Create blueprint
main_bp = Blueprint('main', __name__)

# Initialize healthcare assessment
healthcare = get_healthcare_assessment()

@main_bp.route('/')
def home():
    """Home page - introduction and navigation."""
    try:
        current_app.logger.info("Home page accessed")
        return render_template('index.html')
    except Exception as e:
        current_app.logger.error(f"Error rendering home page: {e}")
        return render_template('error.html', error="Unable to load home page"), 500

@main_bp.route('/symptom-checker')
def symptom_checker():
    """Symptom checker page - assessment form."""
    try:
        current_app.logger.info("Symptom checker page accessed")
        return render_template('symptom_checker.html')
    except Exception as e:
        current_app.logger.error(f"Error rendering symptom checker: {e}")
        return render_template('error.html', error="Unable to load symptom checker"), 500

@main_bp.route('/api/assess', methods=['POST'])
def assess_symptoms():
    """
    API endpoint for symptom assessment.
    Accepts symptom description and returns comprehensive assessment.
    
    Expected JSON:
    {
        "symptoms": "description of symptoms"
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'symptoms' not in data:
            current_app.logger.warning("Assess endpoint called without symptoms")
            return jsonify({
                'error': 'Invalid request',
                'message': 'Please provide symptoms in the request'
            }), 400
        
        symptoms = data.get('symptoms', '').strip()
        
        if len(symptoms) < 3:
            current_app.logger.warning("Symptoms too short")
            return jsonify({
                'error': 'Invalid input',
                'message': 'Please provide more detailed symptom description'
            }), 400
        
        current_app.logger.info(f"Processing assessment for symptoms: {symptoms[:50]}...")
        
        # Get comprehensive assessment
        assessment = healthcare.comprehensive_assessment(symptoms)
        
        return jsonify({
            'success': True,
            'assessment': assessment
        }), 200
        
    except Exception as e:
        current_app.logger.error(f"Error in assess_symptoms: {e}", exc_info=True)
        return jsonify({
            'error': 'Assessment error',
            'message': 'An error occurred during assessment. Please try again.'
        }), 500

@main_bp.route('/results')
def results():
    """Results page - displays assessment results."""
    try:
        current_app.logger.info("Results page accessed")
        return render_template('results.html')
    except Exception as e:
        current_app.logger.error(f"Error rendering results page: {e}")
        return render_template('error.html', error="Unable to load results page"), 500

@main_bp.route('/api/departments')
def get_departments():
    """API endpoint to get list of medical departments."""
    try:
        from app.data_handler import get_data_handler
        data_handler = get_data_handler()
        
        departments = data_handler.get_medical_departments()
        
        current_app.logger.info("Retrieved medical departments list")
        
        return jsonify({
            'success': True,
            'departments': departments
        }), 200
        
    except Exception as e:
        current_app.logger.error(f"Error retrieving departments: {e}")
        return jsonify({
            'error': 'Retrieval error',
            'message': 'Unable to retrieve departments'
        }), 500

@main_bp.route('/api/first-aid/<condition>')
def get_first_aid(condition):
    """
    API endpoint to get first-aid guidance for a specific condition.
    
    Args:
        condition (str): Medical condition
    """
    try:
        if not condition or len(condition) < 2:
            return jsonify({
                'error': 'Invalid condition',
                'message': 'Please provide a valid condition name'
            }), 400
        
        current_app.logger.info(f"Retrieving first-aid guidance for: {condition}")
        
        guidance = healthcare.get_first_aid_guidance(condition)
        
        return jsonify({
            'success': True,
            'first_aid': guidance
        }), 200
        
    except Exception as e:
        current_app.logger.error(f"Error retrieving first-aid: {e}")
        return jsonify({
            'error': 'Retrieval error',
            'message': 'Unable to retrieve first-aid information'
        }), 500

@main_bp.route('/about')
def about():
    """About page - information about QuickCare."""
    try:
        current_app.logger.info("About page accessed")
        return render_template('about.html')
    except Exception as e:
        current_app.logger.error(f"Error rendering about page: {e}")
        return render_template('error.html', error="Unable to load about page"), 500

@main_bp.route('/health')
def health_check():
    """Health check endpoint for monitoring."""
    try:
        return jsonify({
            'status': 'healthy',
            'service': 'QuickCare'
        }), 200
    except Exception as e:
        current_app.logger.error(f"Health check failed: {e}")
        return jsonify({
            'status': 'unhealthy'
        }), 500

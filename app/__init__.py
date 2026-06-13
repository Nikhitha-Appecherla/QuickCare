
"""
Flask application factory and initialization module for QuickCare.
Sets up logging, error handlers, and application context.
"""

from flask import Flask
import logging
from logging.handlers import RotatingFileHandler
import os
from config import Config

def create_app():
    """
    Application factory function.
    Creates and configures the Flask application instance.
    
    Returns:
        Flask: Configured Flask application instance
    """
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Validate configuration
    try:
        Config.validate_config()
    except ValueError as e:
        print(f"Configuration Error: {e}")
        raise
    
    # Setup logging
    setup_logging(app)
    
    # Register error handlers
    register_error_handlers(app)
    
    # Register blueprints
    from app.main import main_bp
    app.register_blueprint(main_bp)
    
    # Log application startup
    app.logger.info("QuickCare application initialized successfully")
    
    return app

def setup_logging(app):
    """
    Configure application logging.
    Sets up both file and console handlers.
    
    Args:
        app (Flask): Flask application instance
    """
    # Create logs directory if it doesn't exist
    if not os.path.exists(Config.LOG_DIR):
        os.makedirs(Config.LOG_DIR)
    
    # Set up rotating file handler
    file_handler = RotatingFileHandler(
        Config.LOG_FILE,
        maxBytes=10485760,  # 10MB
        backupCount=10
    )
    
    # Set up console handler
    console_handler = logging.StreamHandler()
    
    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)
    
    # Set log level
    log_level = getattr(logging, Config.LOG_LEVEL, logging.INFO)
    
    file_handler.setLevel(log_level)
    console_handler.setLevel(log_level)
    app.logger.setLevel(log_level)
    
    # Add handlers to app logger
    app.logger.addHandler(file_handler)
    app.logger.addHandler(console_handler)

def register_error_handlers(app):
    """
    Register error handlers for the application.
    
    Args:
        app (Flask): Flask application instance
    """
    
    @app.errorhandler(404)
    def not_found_error(error):
        """Handle 404 errors."""
        app.logger.warning(f"404 Error: {error}")
        return {
            'error': 'Resource not found',
            'message': 'The requested resource does not exist'
        }, 404
    
    @app.errorhandler(500)
    def internal_error(error):
        """Handle 500 errors."""
        app.logger.error(f"500 Error: {error}")
        return {
            'error': 'Internal server error',
            'message': 'An unexpected error occurred. Please try again later.'
        }, 500
    
    @app.errorhandler(Exception)
    def handle_exception(error):
        """Handle uncaught exceptions."""
        app.logger.error(f"Unhandled Exception: {error}", exc_info=True)
        return {
            'error': 'Unexpected error',
            'message': 'An unexpected error occurred. Please try again later.'
        }, 500

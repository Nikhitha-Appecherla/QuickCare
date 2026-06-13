"""
QuickCare Application Entry Point
Run this file to start the Flask development server
"""

from app import create_app
import logging

# Create the Flask application
app = create_app()

if __name__ == '__main__':
    """
    Run the QuickCare application.
    
    Development Server:
    - Host: localhost (127.0.0.1)
    - Port: 5000
    - Debug mode: Enabled (auto-reload on file changes)
    - Reload on template change: Enabled
    
    To run:
    python run.py
    
    To access:
    Open browser and navigate to http://localhost:5000
    """
    
    app.logger.info("=" * 60)
    app.logger.info("QuickCare Application Starting")
    app.logger.info("=" * 60)
    app.logger.info("Access the application at: http://localhost:5000")
    app.logger.info("Press CTRL+C to stop the server")
    app.logger.info("=" * 60)
    
    # Run the development server
    app.run(
        host='127.0.0.1',
        port=5000,
        debug=True,
        use_reloader=True
    )

import os

# Set SECURITY_MODE env variable to 'secure' to harden the app
SECURITY_MODE = os.environ.get('SECURITY_MODE', 'vulnerable')

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'default_insecure_secret_key_for_testing_123')
    # Use SQLite
    DATABASE = os.path.join(os.path.dirname(__file__), 'database', 'secureflow.db')
    
    # Session Configuration
    SESSION_COOKIE_NAME = 'session'
        
    @staticmethod
    def init_app(app):
        if SECURITY_MODE == 'secure':
            app.config['SESSION_COOKIE_HTTPONLY'] = True
            app.config['SESSION_COOKIE_SECURE'] = True
            app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
        else:
            # Vulnerable mode: Cookies can be accessed via JavaScript
            app.config['SESSION_COOKIE_HTTPONLY'] = False
            app.config['SESSION_COOKIE_SECURE'] = False
            app.config['SESSION_COOKIE_SAMESITE'] = None

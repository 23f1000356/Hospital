from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from flask_caching import Cache
from flask_mail import Mail
import redis
import os
import sys
from werkzeug.exceptions import BadRequest
from datetime import timedelta

db = SQLAlchemy()
jwt = JWTManager()
cache = Cache()
mail = Mail()
redis_client = None

def _set_fallback_config(app):
    """Helper function to set fallback configuration from environment variables"""
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'your-secret-key-change-in-production')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///hospital.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'jwt-secret-key-change-in-production')
    app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=24)
    app.config['REDIS_URL'] = os.getenv('REDIS_URL', 'redis://localhost:6379/0')
    app.config['CACHE_TYPE'] = 'redis'
    app.config['CACHE_REDIS_URL'] = app.config['REDIS_URL']
    app.config['CACHE_DEFAULT_TIMEOUT'] = 600
    app.config['MAIL_SERVER'] = os.getenv('MAIL_SERVER', 'smtp.gmail.com')
    app.config['MAIL_PORT'] = int(os.getenv('MAIL_PORT', 465))
    app.config['MAIL_USE_TLS'] = False
    app.config['MAIL_USE_SSL'] = True
    app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME', 'royvishakha10@gmail.com')
    app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD', 'mimxqctuiglbhovh')
    app.config['MAIL_DEFAULT_SENDER'] = os.getenv('MAIL_DEFAULT_SENDER', 'royvishakha10@gmail.com')

def create_app(config_name='default', config_class=None):
    app = Flask(__name__)

    # Load configuration from run module (where all config classes are defined)
    if config_class:
        app.config.from_object(config_class)
    else:
        # Import config from run module
        # IMPORTANT: Check if we're being called from Celery CLI to avoid circular import
        import importlib
        import sys
        
        # Check if run is in sys.modules and if celery exists (run.py finished loading)
        if 'run' in sys.modules:
            run_module = sys.modules.get('run')
            # Only use config from run if celery exists (run.py finished loading)
            if run_module and hasattr(run_module, 'celery'):
                config_class_name = f'{config_name.capitalize()}Config'
                if hasattr(run_module, config_class_name):
                    config_class = getattr(run_module, config_class_name)
                    app.config.from_object(config_class)
                else:
                    app.config.from_object(run_module.DefaultConfig)
            else:
                # run.py is still loading (circular import in progress)
                # Use environment variables directly to avoid importing run
                # This prevents Celery CLI from getting confused
                _set_fallback_config(app)
        else:
            # run.py is not being imported, safe to import it
            try:
                run_module = importlib.import_module('run')
                config_class_name = f'{config_name.capitalize()}Config'
                if hasattr(run_module, config_class_name):
                    config_class = getattr(run_module, config_class_name)
                    app.config.from_object(config_class)
                else:
                    app.config.from_object(run_module.DefaultConfig)
            except (ImportError, AttributeError):
                # If import fails, use environment variables
                _set_fallback_config(app)

    db.init_app(app)
    jwt.init_app(app)
    
    # Configure JWT error handlers
    @jwt.expired_token_loader
    def expired_token_callback(jwt_header, jwt_payload):
        return jsonify({'error': 'Token has expired'}), 401
    
    @jwt.invalid_token_loader
    def invalid_token_callback(error):
        return jsonify({'error': f'Invalid token: {str(error)}'}), 401
    
    @jwt.unauthorized_loader
    def missing_token_callback(error):
        return jsonify({'error': 'Authorization token is missing'}), 401
    
    # Configure CORS
    # Get allowed origins from environment variable or use defaults
    frontend_url = os.getenv('FRONTEND_URL', 'http://localhost:3000')
    allowed_origins = [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:5000",
        "http://127.0.0.1:5000"
    ]
    
    # Add production frontend URL if provided
    if frontend_url and frontend_url not in allowed_origins:
        allowed_origins.append(frontend_url)
    
    CORS(app, resources={
        r"/api/*": {
            "origins": allowed_origins,
            "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
            "allow_headers": ["Content-Type", "Authorization"]
        }
    })
    
    cache.init_app(app)
    mail.init_app(app)

    global redis_client
    redis_client = redis.from_url(app.config['REDIS_URL'])
    
    # Note: Celery is configured in worker.py via make_celery() function

    from app.routes import auth_routes, admin_routes, doctor_routes, patient_routes, appointment_routes, search_routes, medicine_routes

    app.register_blueprint(auth_routes.bp)
    app.register_blueprint(admin_routes.bp)
    app.register_blueprint(doctor_routes.bp)
    app.register_blueprint(patient_routes.bp)
    app.register_blueprint(appointment_routes.bp)
    app.register_blueprint(search_routes.bp)
    app.register_blueprint(medicine_routes.bp)
    
    # Error handlers
    @app.errorhandler(BadRequest)
    def handle_bad_request(e):
        print(f"BadRequest error: {str(e)}")
        return jsonify({'error': f'Bad request: {str(e)}'}), 400
    
    @app.errorhandler(422)
    def handle_unprocessable_entity(e):
        print(f"422 Unprocessable Entity error: {str(e)}")
        return jsonify({'error': f'Unprocessable entity: {str(e)}'}), 422
    
    @app.errorhandler(500)
    def handle_internal_error(e):
        print(f"500 Internal Server Error: {str(e)}")
        db.session.rollback()
        return jsonify({'error': 'Internal server error'}), 500

    return app

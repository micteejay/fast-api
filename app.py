from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_bcrypt import Bcrypt
from flask_cors import CORS
import os
from datetime import timedelta

# Import blueprints and configuration
from auth.routes import auth_bp
from models.database import db
from config import FLASK_CONFIG, DATABASE_CONFIG, JWT_CONFIG, SECURITY_CONFIG

def create_app():
    app = Flask(__name__)
    
    # Configuration from config.py
    app.config['SECRET_KEY'] = SECURITY_CONFIG['secret_key']
    app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_CONFIG['url']
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {
        'pool_size': DATABASE_CONFIG['pool_size'],
        'max_overflow': DATABASE_CONFIG['max_overflow'],
        'pool_pre_ping': DATABASE_CONFIG['pool_pre_ping']
    }
    app.config['JWT_SECRET_KEY'] = JWT_CONFIG['secret_key']
    app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=JWT_CONFIG['access_token_expires'])
    
    # Initialize extensions
    db.init_app(app)
    jwt = JWTManager(app)
    bcrypt = Bcrypt(app)
    CORS(app)
    
    # Register blueprints
    app.register_blueprint(auth_bp)
    
    # Create tables
    with app.app_context():
        db.create_all()
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(
        debug=FLASK_CONFIG['debug'],
        host=FLASK_CONFIG['host'],
        port=FLASK_CONFIG['port']
    )

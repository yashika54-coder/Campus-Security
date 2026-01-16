from flask import Flask, jsonify, send_from_directory, request, g
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_wtf.csrf import CSRFProtect
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from datetime import datetime, timedelta
import secrets
import re
import os
from dotenv import load_dotenv
from database import db

# Ensure Flask CLI does not auto-load .env (we handle it manually below)
os.environ.setdefault('FLASK_SKIP_DOTENV', '1')

# Load .env from the same directory as app.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
dotenv_path = os.path.join(BASE_DIR, '.env')

try:
    load_dotenv(dotenv_path)
    print(f"Environment variables loaded from .env file at {dotenv_path}")
    # Verify key was loaded
    if os.getenv('ENCRYPTION_KEY'):
        print("✓ ENCRYPTION_KEY loaded successfully")
except Exception as e:
    print(f"Warning: Could not load .env file: {e}")
    print("Using default environment variables")

app = Flask(__name__, static_folder='static', static_url_path='/static')
# Prefer the bundled database inside the instance folder, relative to this file
instance_dir = os.path.join(BASE_DIR, 'instance')
os.makedirs(instance_dir, exist_ok=True)
default_db_path = os.path.join(instance_dir, 'campus_security.db')
# Use forward slashes for SQLite URI on Windows
default_db_uri = f"sqlite:///{default_db_path.replace(os.sep, '/')}"
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', default_db_uri)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')
app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', app.config['SECRET_KEY'])
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=1)
app.config['JWT_REFRESH_TOKEN_EXPIRES'] = timedelta(days=7)
app.config['JWT_COOKIE_SECURE'] = os.getenv('FLASK_ENV') == 'production'
app.config['JWT_COOKIE_CSRF_PROTECT'] = False  # Disabled for development
app.config['JWT_TOKEN_LOCATION'] = ['cookies', 'headers']
app.config['JWT_COOKIE_SAMESITE'] = 'Strict'
app.config['SESSION_COOKIE_SAMESITE'] = 'Strict'
app.config['SESSION_COOKIE_SECURE'] = os.getenv('FLASK_ENV') == 'production'
app.config['WTF_CSRF_ENABLED'] = False  # Disable CSRF for development

# Initialize extensions
allowed_origins = os.getenv('CORS_ORIGINS', 'http://localhost:5000,http://127.0.0.1:5000').split(',')
CORS(app, resources={r"/api/*": {"origins": allowed_origins}}, supports_credentials=True)
jwt = JWTManager(app)
csrf = CSRFProtect(app)

# Configure CSRF to exempt auth endpoints
app.config['WTF_CSRF_CHECK_DEFAULT'] = False  # We'll enable it selectively

# Disable rate limiting for development
if os.getenv('FLASK_ENV') == 'production':
    limiter = Limiter(
        get_remote_address,
        app=app,
        default_limits=["200 per day", "50 per hour"],
        storage_uri="memory://"
    )
else:
    # No rate limiting in development
    limiter = Limiter(
        get_remote_address,
        app=app,
        default_limits=[],  # No limits
        storage_uri="memory://"
    )
db.init_app(app)

# Import models and routes after db initialization
import models
from routes import dashboard, entities, timeline, alerts, predictions, settings, facial_recognition, auth, upload_face, cctv

# Register blueprints
app.register_blueprint(auth.bp)  # Register auth blueprint first
app.register_blueprint(dashboard.bp)
app.register_blueprint(entities.bp)
app.register_blueprint(timeline.bp)
app.register_blueprint(alerts.bp)
app.register_blueprint(predictions.bp)
app.register_blueprint(settings.bp)
app.register_blueprint(facial_recognition.bp)
app.register_blueprint(upload_face.bp)  # Face upload API
app.register_blueprint(cctv.bp)  # CCTV monitoring API

# Apply rate limiting to sensitive endpoints (only in production)
if os.getenv('FLASK_ENV') == 'production':
    limiter.limit("5 per minute")(auth.bp)
    limiter.limit("3 per minute")(settings.bp)
    limiter.limit("6 per minute")(alerts.bp)
    limiter.limit("6 per minute")(facial_recognition.bp)
    limiter.limit("10 per minute")(predictions.bp)

# Import LLM module (uses mock service if PyTorch not available)
try:
    from routes import llm
    app.register_blueprint(llm.bp)
    print("AI Assistant module loaded")
except Exception as e:
    print(f"WARNING: AI Assistant module failed to load: {e}")
    print("Check routes/llm.py for errors")

# Apply API protection middleware to all routes
from routes.auth import api_protection_middleware

# Generate a per-request CSP nonce
@app.before_request
def set_csp_nonce():
    g.csp_nonce = secrets.token_urlsafe(16)

app.before_request(api_protection_middleware())

# Security headers
@app.after_request
def apply_security_headers(response):
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['Referrer-Policy'] = 'no-referrer'
    
    # For development, use a more permissive CSP
    if os.getenv('FLASK_ENV') == 'development':
        # Development CSP - allows inline scripts and styles
        csp = (
            "default-src 'self'; "
            "script-src 'self' 'unsafe-inline' https://cdn.tailwindcss.com https://cdn.jsdelivr.net https://unpkg.com https://cdnjs.cloudflare.com; "
            "style-src 'self' 'unsafe-inline' https://cdn.tailwindcss.com https://cdn.jsdelivr.net https://unpkg.com https://cdnjs.cloudflare.com; "
            "img-src 'self' data: blob:; "
            "font-src 'self' data: https://cdn.jsdelivr.net https://unpkg.com https://cdnjs.cloudflare.com; "
            "connect-src 'self' https://cdn.jsdelivr.net https://unpkg.com; "
            "frame-ancestors 'none'"
        )
    else:
        # Production CSP - stricter with nonces
        nonce = getattr(g, 'csp_nonce', None)
        cdn_hosts = [
            "https://cdn.tailwindcss.com",
            "https://cdn.jsdelivr.net",
            "https://unpkg.com",
            "https://cdnjs.cloudflare.com"
        ]
        # Allow 'unsafe-inline' to support static HTML pages with inline scripts (e.g., Login.html)
        # Note: For a stricter setup, replace inline scripts with external files or ensure nonce injection.
        script_src = (
            f"script-src 'self' 'unsafe-inline' 'nonce-{nonce}' " + " ".join(cdn_hosts)
            if nonce else "script-src 'self' 'unsafe-inline' " + " ".join(cdn_hosts)
        )
        style_src = (
            f"style-src 'self' 'nonce-{nonce}' 'unsafe-inline' " + " ".join(cdn_hosts)
            if nonce else "style-src 'self' 'unsafe-inline' " + " ".join(cdn_hosts)
        )
        connect_src = (
            "connect-src 'self' https://cdn.jsdelivr.net https://unpkg.com"
        )
        csp = (
            "default-src 'self'; "
            f"{script_src}; "
            f"{style_src}; "
            "img-src 'self' data: blob:; "
            "font-src 'self' data:; "
            f"{connect_src}; "
            "frame-ancestors 'none'"
        )
        
        # Inject nonce into inline <script> and <style> tags for HTML responses
        try:
            if nonce and response.mimetype == 'text/html' and response.direct_passthrough is False:
                html = response.get_data(as_text=True)
                html = re.sub(r"<script(?![^>]*nonce=)", f"<script nonce=\"{nonce}\"", html, flags=re.IGNORECASE)
                html = re.sub(r"<style(?![^>]*nonce=)", f"<style nonce=\"{nonce}\"", html, flags=re.IGNORECASE)
                response.set_data(html)
        except Exception:
            pass
    
    response.headers['Content-Security-Policy'] = csp
    
    # Permissions policy - Allow camera for facial recognition
    response.headers['Permissions-Policy'] = (
        "geolocation=(), microphone=(), camera=(self), interest-cohort=()"
    )
    
    if os.getenv('FLASK_ENV') == 'production':
        response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
    
    return response

@app.route('/api/health', methods=['GET'])
def health_check():
    from datetime import timezone
    return jsonify({'status': 'healthy', 'timestamp': datetime.now(timezone.utc).isoformat()})

# Serve HTML files
@app.route('/')
def index():
    return send_from_directory('.', 'Index.html')

@app.route('/<path:path>')
def serve_html(path):
    if path.endswith('.html'):
        return send_from_directory('.', path)
    return send_from_directory('.', path)

if __name__ == '__main__':
    # Database tables already exist - no need to create
    # with app.app_context():
    #     db.create_all()
    # Run without the Werkzeug reloader to keep a single process (easier to test locally)
    app.run(debug=True, use_reloader=False, host='0.0.0.0', port=5000)

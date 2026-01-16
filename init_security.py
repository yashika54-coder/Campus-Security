"""
Security Initialization Script
Creates database tables and default admin user
"""

import os
from app import app, db
from models import User
from audit_service import AuditLog
from encryption_service import encryption_service
from cryptography.fernet import Fernet

def init_database():
    """Initialize database with all tables"""
    with app.app_context():
        print("Creating database tables...")
        db.create_all()
        print("[OK] Database tables created")

def create_default_admin():
    """Create default admin user if none exists"""
    with app.app_context():
        admin = User.query.filter_by(role='admin').first()
        
        if not admin:
            print("\nCreating default admin user...")
            admin = User(
                username='admin',
                email='admin@campus.edu',
                role='admin'
            )
            admin.set_password('admin123')  # Change this in production!
            
            db.session.add(admin)
            db.session.commit()
            
            print("[OK] Default admin user created")
            print("  Username: admin")
            print("  Password: admin123")
            print("  WARNING: CHANGE THIS PASSWORD IMMEDIATELY!")
        else:
            print("\n[OK] Admin user already exists")

def create_sample_users():
    """Create sample users for testing"""
    with app.app_context():
        # Check if sample users exist
        if User.query.filter_by(username='security_officer').first():
            print("\n[OK] Sample users already exist")
            return
        
        print("\nCreating sample users...")
        
        # Security officer
        security = User(
            username='security_officer',
            email='security@campus.edu',
            role='security'
        )
        security.set_password('security123')
        db.session.add(security)
        
        # Regular viewer
        viewer = User(
            username='viewer',
            email='viewer@campus.edu',
            role='user'
        )
        viewer.set_password('viewer123')
        db.session.add(viewer)
        
        db.session.commit()
        
        print("[OK] Sample users created:")
        print("  Security Officer - username: security_officer, password: security123")
        print("  Viewer - username: viewer, password: viewer123")

def generate_encryption_key():
    """Generate encryption key if not exists"""
    if not os.getenv('ENCRYPTION_KEY'):
        key = Fernet.generate_key().decode()
        print("\nWARNING: No ENCRYPTION_KEY found in .env file")
        print("Generated new encryption key:")
        print(f"ENCRYPTION_KEY={key}")
        print("\nAdd this to your .env file!")
        return key
    else:
        print("\n[OK] Encryption key found in environment")
        return os.getenv('ENCRYPTION_KEY')

def check_security_config():
    """Check security configuration"""
    print("\n=== Security Configuration Check ===")
    
    # Check SECRET_KEY
    if os.getenv('SECRET_KEY') == 'dev-secret-key':
        print("WARNING: Using default SECRET_KEY - change this in production!")
    else:
        print("[OK] Custom SECRET_KEY configured")
    
    # Check JWT_SECRET_KEY
    if os.getenv('JWT_SECRET_KEY'):
        print("[OK] JWT_SECRET_KEY configured")
    else:
        print("WARNING: No JWT_SECRET_KEY - using SECRET_KEY")
    
    # Check ENCRYPTION_KEY
    if os.getenv('ENCRYPTION_KEY'):
        print("[OK] ENCRYPTION_KEY configured")
    else:
        print("WARNING: No ENCRYPTION_KEY - will generate one")
    
    # Check FLASK_ENV
    env = os.getenv('FLASK_ENV', 'development')
    print(f"Environment: {env}")
    if env == 'production':
        print("[OK] Production mode - secure cookies enabled")
    else:
        print("WARNING: Development mode - secure cookies disabled")

if __name__ == '__main__':
    print("=== Campus Security System - Security Initialization ===\n")
    
    # Check configuration
    check_security_config()
    
    # Generate encryption key if needed
    generate_encryption_key()
    
    # Initialize database
    init_database()
    
    # Create default admin
    create_default_admin()
    
    # Create sample users
    create_sample_users()
    
    print("\n=== Initialization Complete ===")
    print("\nNext steps:")
    print("1. Update .env file with generated keys")
    print("2. Change default passwords")
    print("3. Run: python app.py")
    print("\nFor production deployment:")
    print("1. Set FLASK_ENV=production")
    print("2. Use strong SECRET_KEY and JWT_SECRET_KEY")
    print("3. Enable HTTPS")
    print("4. Configure proper CORS_ORIGINS")

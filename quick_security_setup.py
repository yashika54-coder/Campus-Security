"""
Quick Security Setup - Adds security tables and users to existing database
"""

import sqlite3
import bcrypt
from cryptography.fernet import Fernet

# Database path
DB_PATH = 'instance/campus_security.db'

def create_security_tables():
    """Create security tables"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Create users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username VARCHAR(50) UNIQUE NOT NULL,
            email VARCHAR(100) UNIQUE NOT NULL,
            password_hash VARCHAR(128) NOT NULL,
            role VARCHAR(20) DEFAULT 'user',
            is_active BOOLEAN DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            last_login TIMESTAMP
        )
    ''')
    
    # Create audit_logs table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS audit_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            username VARCHAR(50),
            action VARCHAR(100) NOT NULL,
            resource_type VARCHAR(50) NOT NULL,
            resource_id VARCHAR(100),
            ip_address VARCHAR(45),
            user_agent VARCHAR(500),
            details TEXT,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    print("[OK] Security tables created")
    return conn

def create_users(conn):
    """Create default users"""
    cursor = conn.cursor()
    
    # Check if admin exists
    cursor.execute("SELECT * FROM users WHERE username = 'admin'")
    if cursor.fetchone():
        print("[OK] Admin user already exists")
    else:
        # Create admin
        password_hash = bcrypt.hashpw('admin123'.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        cursor.execute('''
            INSERT INTO users (username, email, password_hash, role)
            VALUES (?, ?, ?, ?)
        ''', ('admin', 'admin@campus.edu', password_hash, 'admin'))
        print("[OK] Admin user created: admin / admin123")
    
    # Check if security officer exists
    cursor.execute("SELECT * FROM users WHERE username = 'security_officer'")
    if cursor.fetchone():
        print("[OK] Security officer already exists")
    else:
        # Create security officer
        password_hash = bcrypt.hashpw('security123'.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        cursor.execute('''
            INSERT INTO users (username, email, password_hash, role)
            VALUES (?, ?, ?, ?)
        ''', ('security_officer', 'security@campus.edu', password_hash, 'security'))
        print("[OK] Security officer created: security_officer / security123")
    
    # Check if viewer exists
    cursor.execute("SELECT * FROM users WHERE username = 'viewer'")
    if cursor.fetchone():
        print("[OK] Viewer user already exists")
    else:
        # Create viewer
        password_hash = bcrypt.hashpw('viewer123'.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        cursor.execute('''
            INSERT INTO users (username, email, password_hash, role)
            VALUES (?, ?, ?, ?)
        ''', ('viewer', 'viewer@campus.edu', password_hash, 'user'))
        print("[OK] Viewer user created: viewer / viewer123")
    
    conn.commit()

def main():
    print("=== Quick Security Setup ===\n")
    
    try:
        conn = create_security_tables()
        create_users(conn)
        conn.close()
        
        print("\n=== Setup Complete ===")
        print("\nDefault Users:")
        print("  Admin:            admin / admin123")
        print("  Security Officer: security_officer / security123")
        print("  Viewer:           viewer / viewer123")
        print("\nWARNING: Change these passwords immediately!")
        print("\nYou can now start the app with: python app.py")
        print("Then login at: http://localhost:5000/Login.html")
        
    except Exception as e:
        print(f"ERROR: {e}")
        return 1
    
    return 0

if __name__ == '__main__':
    exit(main())

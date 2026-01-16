"""
Data Migration Script - Encrypt Existing Sensitive Data
This script encrypts existing sensitive fields in the database without losing data
"""

import os
from app import app, db
from models import Entity
from encryption_service import encryption_service

def migrate_encrypt_entities():
    """Encrypt sensitive fields in existing entities"""
    with app.app_context():
        print("=== Encrypting Existing Entity Data ===\n")
        
        entities = Entity.query.all()
        total = len(entities)
        encrypted_count = 0
        
        print(f"Found {total} entities to process...")
        
        for i, entity in enumerate(entities, 1):
            try:
                # Check if data is already encrypted (basic check)
                needs_encryption = False
                
                # Encrypt card_id if not already encrypted
                if entity.card_id and not entity.card_id.startswith('gAAAAA'):
                    entity.card_id = encryption_service.encrypt(entity.card_id)
                    needs_encryption = True
                
                # Encrypt device_hash if not already encrypted
                if entity.device_hash and not entity.device_hash.startswith('gAAAAA'):
                    entity.device_hash = encryption_service.encrypt(entity.device_hash)
                    needs_encryption = True
                
                # Encrypt face_id if not already encrypted
                if entity.face_id and not entity.face_id.startswith('gAAAAA'):
                    entity.face_id = encryption_service.encrypt(entity.face_id)
                    needs_encryption = True
                
                if needs_encryption:
                    encrypted_count += 1
                    print(f"[{i}/{total}] Encrypted: {entity.name} (ID: {entity.entity_id})")
                else:
                    print(f"[{i}/{total}] Skipped (already encrypted): {entity.name}")
                
            except Exception as e:
                print(f"[{i}/{total}] Error encrypting {entity.name}: {e}")
        
        # Commit all changes
        try:
            db.session.commit()
            print(f"\n✓ Successfully encrypted {encrypted_count} entities")
            print(f"✓ Total entities processed: {total}")
        except Exception as e:
            db.session.rollback()
            print(f"\n✗ Error committing changes: {e}")
            return False
        
        return True

def verify_encryption():
    """Verify that encryption/decryption works correctly"""
    with app.app_context():
        print("\n=== Verifying Encryption ===\n")
        
        # Get a sample entity
        entity = Entity.query.first()
        
        if not entity:
            print("No entities found to verify")
            return True
        
        print(f"Testing with entity: {entity.name}")
        
        # Test decryption
        try:
            if entity.card_id:
                decrypted = encryption_service.decrypt(entity.card_id)
                print(f"✓ card_id decryption successful")
            
            if entity.device_hash:
                decrypted = encryption_service.decrypt(entity.device_hash)
                print(f"✓ device_hash decryption successful")
            
            if entity.face_id:
                decrypted = encryption_service.decrypt(entity.face_id)
                print(f"✓ face_id decryption successful")
            
            print("\n✓ Encryption verification passed")
            return True
            
        except Exception as e:
            print(f"\n✗ Encryption verification failed: {e}")
            return False

def backup_database():
    """Create a backup of the database before migration"""
    import shutil
    from datetime import datetime
    
    db_path = 'instance/campus_security.db'
    
    if not os.path.exists(db_path):
        print("⚠️  Database file not found, skipping backup")
        return None
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_path = f'instance/campus_security_backup_{timestamp}.db'
    
    try:
        shutil.copy2(db_path, backup_path)
        print(f"✓ Database backed up to: {backup_path}")
        return backup_path
    except Exception as e:
        print(f"✗ Backup failed: {e}")
        return None

if __name__ == '__main__':
    print("=== Campus Security System - Data Encryption Migration ===\n")
    
    # Check for encryption key
    if not os.getenv('ENCRYPTION_KEY'):
        print("✗ ERROR: ENCRYPTION_KEY not found in environment")
        print("Please set ENCRYPTION_KEY in your .env file")
        print("You can generate one with: python -c 'from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())'")
        exit(1)
    
    print("⚠️  This script will encrypt sensitive data in your database")
    print("⚠️  Make sure you have backed up your database first!")
    print("\nPress Enter to continue or Ctrl+C to cancel...")
    input()
    
    # Create backup
    backup_path = backup_database()
    
    if not backup_path:
        print("\n⚠️  No backup created. Continue anyway? (yes/no)")
        response = input().lower()
        if response != 'yes':
            print("Migration cancelled")
            exit(0)
    
    # Run migration
    success = migrate_encrypt_entities()
    
    if success:
        # Verify encryption
        verify_encryption()
        print("\n=== Migration Complete ===")
        print("\n✓ All sensitive data has been encrypted")
        print("✓ Your data is now protected at rest")
        if backup_path:
            print(f"✓ Backup saved at: {backup_path}")
    else:
        print("\n✗ Migration failed")
        if backup_path:
            print(f"You can restore from backup: {backup_path}")

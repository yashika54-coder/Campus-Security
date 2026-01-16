"""
Encryption Service for Campus Security System
Handles encryption/decryption of sensitive fields using Fernet (symmetric encryption)
"""

from cryptography.fernet import Fernet
import os
import base64

class EncryptionService:
    def __init__(self):
        # Get encryption key from environment or generate one
        key = os.getenv('ENCRYPTION_KEY')
        if not key or key.strip() == '':
            # Generate a new key if not set (for development)
            key = Fernet.generate_key().decode()
            print(f"⚠️  No ENCRYPTION_KEY found. Generated new key: {key}")
            print("   Add this to your .env file: ENCRYPTION_KEY=" + key)
        
        if isinstance(key, str):
            key = key.encode()
        
        self.cipher = Fernet(key)
    
    def encrypt(self, data):
        """Encrypt sensitive data"""
        if data is None or data == '':
            return None
        
        if isinstance(data, str):
            data = data.encode()
        
        encrypted = self.cipher.encrypt(data)
        return base64.urlsafe_b64encode(encrypted).decode()
    
    def decrypt(self, encrypted_data):
        """Decrypt sensitive data"""
        if encrypted_data is None or encrypted_data == '':
            return None
        
        # Check if data is already decrypted (plain text)
        # Encrypted data starts with 'gAAAAA' after base64 encoding
        if not encrypted_data.startswith('gAAAAA'):
            # Data is not encrypted, return as-is
            return encrypted_data
        
        try:
            decoded = base64.urlsafe_b64decode(encrypted_data.encode())
            decrypted = self.cipher.decrypt(decoded)
            return decrypted.decode()
        except Exception as e:
            print(f"Decryption error: {e}")
            # If decryption fails, return the original data
            return encrypted_data
    
    def mask_field(self, data, visible_chars=4):
        """Mask sensitive data for viewer role"""
        if not data or len(data) <= visible_chars:
            return '****'
        
        # If data is encrypted, decrypt it first before masking
        if data.startswith('gAAAAA'):
            try:
                data = self.decrypt(data)
                if not data:
                    return '****'
            except:
                return '****'
        
        return data[:visible_chars] + '*' * (len(data) - visible_chars)

# Global instance
encryption_service = EncryptionService()

def encrypt_sensitive_fields(entity_dict):
    """Encrypt sensitive fields in entity dictionary"""
    sensitive_fields = ['card_id', 'device_hash', 'face_id']
    
    for field in sensitive_fields:
        if field in entity_dict and entity_dict[field]:
            entity_dict[field] = encryption_service.encrypt(entity_dict[field])
    
    return entity_dict

def decrypt_sensitive_fields(entity_dict):
    """Decrypt sensitive fields in entity dictionary"""
    sensitive_fields = ['card_id', 'device_hash', 'face_id']
    
    for field in sensitive_fields:
        if field in entity_dict and entity_dict[field]:
            entity_dict[field] = encryption_service.decrypt(entity_dict[field])
    
    return entity_dict

def mask_sensitive_fields(entity_dict):
    """Mask sensitive fields for viewer role"""
    sensitive_fields = ['card_id', 'device_hash', 'face_id']
    
    for field in sensitive_fields:
        if field in entity_dict and entity_dict[field]:
            entity_dict[field] = encryption_service.mask_field(entity_dict[field])
    
    return entity_dict

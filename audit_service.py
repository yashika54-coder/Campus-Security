"""
Audit Logging Service for Campus Security System
Tracks all sensitive operations with user, IP, and timestamp
"""

from database import db
from datetime import datetime
try:
    from flask import request
except:
    request = None
import json

class AuditLog(db.Model):
    __tablename__ = 'audit_logs'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, nullable=True)
    username = db.Column(db.String(50), nullable=True)
    action = db.Column(db.String(100), nullable=False)
    resource_type = db.Column(db.String(50), nullable=False)
    resource_id = db.Column(db.String(100), nullable=True)
    ip_address = db.Column(db.String(45), nullable=True)
    user_agent = db.Column(db.String(500), nullable=True)
    details = db.Column(db.JSON, nullable=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'username': self.username,
            'action': self.action,
            'resource_type': self.resource_type,
            'resource_id': self.resource_id,
            'ip_address': self.ip_address,
            'timestamp': self.timestamp.isoformat(),
            'details': self.details
        }

class AuditService:
    @staticmethod
    def log_action(user_id, username, action, resource_type, resource_id=None, details=None):
        """Log an audit event"""
        try:
            # Get IP address from request
            ip_address = request.remote_addr if request else None
            user_agent = request.headers.get('User-Agent', '')[:500] if request else None
            
            audit_log = AuditLog(
                user_id=user_id,
                username=username,
                action=action,
                resource_type=resource_type,
                resource_id=str(resource_id) if resource_id else None,
                ip_address=ip_address,
                user_agent=user_agent,
                details=details
            )
            
            db.session.add(audit_log)
            db.session.commit()
            
            return True
        except Exception as e:
            print(f"Audit logging error: {e}")
            db.session.rollback()
            return False
    
    @staticmethod
    def get_logs(filters=None, limit=100, offset=0):
        """Retrieve audit logs with optional filters"""
        query = AuditLog.query
        
        if filters:
            if 'user_id' in filters:
                query = query.filter_by(user_id=filters['user_id'])
            if 'action' in filters:
                query = query.filter_by(action=filters['action'])
            if 'resource_type' in filters:
                query = query.filter_by(resource_type=filters['resource_type'])
            if 'start_date' in filters:
                query = query.filter(AuditLog.timestamp >= filters['start_date'])
            if 'end_date' in filters:
                query = query.filter(AuditLog.timestamp <= filters['end_date'])
        
        total = query.count()
        logs = query.order_by(AuditLog.timestamp.desc()).limit(limit).offset(offset).all()
        
        return {
            'logs': [log.to_dict() for log in logs],
            'total': total,
            'limit': limit,
            'offset': offset
        }

# Convenience function for logging
def log_audit(user_id, username, action, resource_type, resource_id=None, details=None):
    """Convenience function to log audit events"""
    return AuditService.log_action(user_id, username, action, resource_type, resource_id, details)

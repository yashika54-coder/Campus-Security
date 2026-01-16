"""
LLM Protection Service
Automatically redacts PII from prompts for non-admin users
"""

import re

class LLMProtectionService:
    """Service to protect sensitive data in LLM prompts"""
    
    # Patterns for PII detection
    EMAIL_PATTERN = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    PHONE_PATTERN = r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b'
    SSN_PATTERN = r'\b\d{3}-\d{2}-\d{4}\b'
    CARD_ID_PATTERN = r'\b[A-Z0-9]{8,16}\b'
    
    @staticmethod
    def redact_pii(text, role='user'):
        """
        Redact PII from text based on user role
        Admin users see full data, others see redacted versions
        """
        if role == 'admin':
            return text  # Admins see everything
        
        if not text:
            return text
        
        # Redact emails
        text = re.sub(
            LLMProtectionService.EMAIL_PATTERN,
            '[EMAIL_REDACTED]',
            text
        )
        
        # Redact phone numbers
        text = re.sub(
            LLMProtectionService.PHONE_PATTERN,
            '[PHONE_REDACTED]',
            text
        )
        
        # Redact SSN
        text = re.sub(
            LLMProtectionService.SSN_PATTERN,
            '[SSN_REDACTED]',
            text
        )
        
        return text
    
    @staticmethod
    def sanitize_entity_data(entity_data, role='user'):
        """
        Sanitize entity data before sending to LLM
        Remove or mask sensitive fields based on role
        """
        if role == 'admin':
            return entity_data  # Admins get full data
        
        # Create a copy to avoid modifying original
        sanitized = entity_data.copy() if entity_data else {}
        
        # Remove or mask sensitive fields for non-admin users
        sensitive_fields = ['card_id', 'device_hash', 'face_id', 'email']
        
        for field in sensitive_fields:
            if field in sanitized:
                if role == 'security':
                    # Security officers see masked versions
                    sanitized[field] = '[REDACTED]'
                else:
                    # Regular users don't see these fields at all
                    del sanitized[field]
        
        return sanitized
    
    @staticmethod
    def sanitize_context(context_data, role='user'):
        """
        Sanitize all context data before building LLM prompt
        """
        sanitized_context = {}
        
        if 'entity_data' in context_data:
            sanitized_context['entity_data'] = LLMProtectionService.sanitize_entity_data(
                context_data['entity_data'],
                role
            )
        
        # Activities are generally safe, but redact any PII in descriptions
        if 'activities' in context_data:
            sanitized_activities = []
            for activity in context_data['activities']:
                sanitized_activity = activity.copy()
                if 'description' in sanitized_activity:
                    sanitized_activity['description'] = LLMProtectionService.redact_pii(
                        sanitized_activity['description'],
                        role
                    )
                sanitized_activities.append(sanitized_activity)
            sanitized_context['activities'] = sanitized_activities
        
        # Predictions and alerts are generally safe
        if 'predictions' in context_data:
            sanitized_context['predictions'] = context_data['predictions']
        
        if 'alerts' in context_data:
            sanitized_context['alerts'] = context_data['alerts']
        
        return sanitized_context

# Global instance
llm_protection = LLMProtectionService()

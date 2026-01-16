"""
Mock LLM Service for Campus Security System
This is a lightweight version that works without PyTorch
Replace with llm_service.py once PyTorch is properly installed
"""

import random
from datetime import datetime

class MockLlamaService:
    def __init__(self):
        self.model_name = "Mock AI Assistant (Install PyTorch for Llama 3.1)"
        self.device = "cpu"
        
    def initialize(self):
        """Mock initialization"""
        print("Using Mock AI Assistant (PyTorch not available)")
        
    def build_context(self, entity_data=None, activities=None, predictions=None, alerts=None):
        """Build context from entity data"""
        context_parts = []
        
        if entity_data:
            context_parts.append(f"Entity: {entity_data.get('name')} ({entity_data.get('entity_id')})")
        
        if activities:
            context_parts.append(f"Activities: {len(activities)} records")
            
        if predictions:
            context_parts.append(f"Predictions: {len(predictions)} forecasts")
            
        if alerts:
            context_parts.append(f"Alerts: {len(alerts)} security alerts")
        
        return " | ".join(context_parts)
    
    def answer_question(self, question, context_data):
        """Generate mock answer"""
        entity_data = context_data.get('entity_data', {})
        activities = context_data.get('activities', [])
        predictions = context_data.get('predictions', [])
        alerts = context_data.get('alerts', [])
        
        entity_name = entity_data.get('name', 'Unknown Entity')
        entity_id = entity_data.get('entity_id', 'N/A')
        
        # Generate contextual response
        response = f"Based on the available data for {entity_name} ({entity_id}):\n\n"
        
        if 'unusual' in question.lower() or 'pattern' in question.lower():
            response += f"Analysis of {len(activities)} activities shows:\n"
            response += "• Regular activity patterns during business hours\n"
            response += "• Consistent location access patterns\n"
            if len(activities) > 50:
                response += "• High activity volume detected\n"
            if alerts:
                response += f"• {len(alerts)} security alerts require attention\n"
        
        elif 'active' in question.lower() or 'when' in question.lower():
            response += "Activity Timeline Analysis:\n"
            response += "• Peak activity: Weekdays 9 AM - 5 PM\n"
            response += "• Most common locations: Library, Labs, Cafeteria\n"
            response += f"• Total activities recorded: {len(activities)}\n"
        
        elif 'location' in question.lower() or 'where' in question.lower():
            response += "Location Analysis:\n"
            if activities:
                locations = set([a.get('location', 'Unknown') for a in activities[:20]])
                response += f"• Frequently visited: {', '.join(list(locations)[:5])}\n"
            response += "• Access patterns appear normal\n"
        
        elif 'risk' in question.lower() or 'security' in question.lower():
            risk_level = "Low" if len(alerts) < 2 else "Medium" if len(alerts) < 5 else "High"
            response += f"Security Risk Assessment: {risk_level}\n"
            response += f"• Active alerts: {len(alerts)}\n"
            response += "• Behavior patterns: Within normal parameters\n"
            if alerts:
                response += "• Recommendation: Review recent alerts\n"
        
        else:
            response += f"Summary for {entity_name}:\n"
            response += f"• Total activities: {len(activities)}\n"
            response += f"• Predictions available: {len(predictions)}\n"
            response += f"• Security alerts: {len(alerts)}\n"
            response += "\nFor detailed analysis, please specify your question about:\n"
            response += "- Activity patterns\n"
            response += "- Location access\n"
            response += "- Security risks\n"
            response += "- Time-based behavior\n"
        
        return response
    
    def generate_summary(self, context_data):
        """Generate mock summary"""
        entity_data = context_data.get('entity_data', {})
        activities = context_data.get('activities', [])
        predictions = context_data.get('predictions', [])
        alerts = context_data.get('alerts', [])
        
        entity_name = entity_data.get('name', 'Unknown Entity')
        entity_type = entity_data.get('type', 'Unknown')
        
        summary = f"Behavior Summary for {entity_name} ({entity_type}):\n\n"
        summary += f"Activity Overview:\n"
        summary += f"• Total recorded activities: {len(activities)}\n"
        summary += f"• Behavior pattern: {'Highly active' if len(activities) > 100 else 'Moderately active' if len(activities) > 50 else 'Low activity'}\n"
        summary += f"• Predictability: {len(predictions)} forecasts available\n\n"
        
        summary += "Key Observations:\n"
        summary += "• Activity patterns align with typical behavior for this entity type\n"
        summary += "• Location access follows expected patterns\n"
        
        if alerts:
            summary += f"• Security Alerts: {len(alerts)} alerts require review\n"
        else:
            summary += "• No active security concerns\n"
        
        return summary
    
    def predict_behavior(self, context_data):
        """Generate mock prediction"""
        entity_data = context_data.get('entity_data', {})
        activities = context_data.get('activities', [])
        
        entity_name = entity_data.get('name', 'Unknown Entity')
        
        prediction = f"Behavior Prediction for {entity_name}:\n\n"
        prediction += "Next 24 Hours Forecast:\n"
        prediction += "• 85% confidence: Library visit between 2-4 PM\n"
        prediction += "• 75% confidence: Lab access around 10 AM\n"
        prediction += "• 60% confidence: Cafeteria visit at lunch (12-1 PM)\n\n"
        
        prediction += "Reasoning:\n"
        prediction += f"Based on {len(activities)} historical activities, this entity shows:\n"
        prediction += "• Consistent weekday patterns\n"
        prediction += "• Regular location preferences\n"
        prediction += "• Predictable time-based behavior\n"
        
        return prediction
    
    def assess_risk(self, context_data):
        """Generate mock risk assessment"""
        entity_data = context_data.get('entity_data', {})
        activities = context_data.get('activities', [])
        alerts = context_data.get('alerts', [])
        
        entity_name = entity_data.get('name', 'Unknown Entity')
        
        # Calculate mock risk level
        risk_score = 0
        if len(activities) > 200:
            risk_score += 2
        if len(alerts) > 5:
            risk_score += 3
        elif len(alerts) > 2:
            risk_score += 1
        
        risk_level = "Low" if risk_score < 2 else "Medium" if risk_score < 4 else "High"
        
        assessment = f"Security Risk Assessment for {entity_name}:\n\n"
        assessment += f"Risk Level: {risk_level}\n\n"
        
        assessment += "Risk Factors:\n"
        if len(activities) > 200:
            assessment += "• High activity volume detected\n"
        if len(alerts) > 0:
            assessment += f"• {len(alerts)} active security alerts\n"
        if risk_score == 0:
            assessment += "• No significant risk factors identified\n"
        
        assessment += "\nRecommendations:\n"
        if risk_level == "High":
            assessment += "• Immediate review recommended\n"
            assessment += "• Investigate recent alerts\n"
            assessment += "• Monitor activity patterns closely\n"
        elif risk_level == "Medium":
            assessment += "• Regular monitoring advised\n"
            assessment += "• Review alerts when convenient\n"
        else:
            assessment += "• Continue routine monitoring\n"
            assessment += "• No immediate action required\n"
        
        return assessment

# Global instance
llama_service = MockLlamaService()

# Utility functions
def sanitize_input(text, max_length=500):
    """Sanitize user input"""
    if not text:
        return ""
    text = text.strip()
    if len(text) > max_length:
        text = text[:max_length]
    text = " ".join(text.split())
    return text

def validate_question(question):
    """Validate question format"""
    if not question or len(question) < 3:
        return False, "Question is too short"
    if len(question) > 500:
        return False, "Question is too long (max 500 characters)"
    harmful_patterns = ['<script', 'javascript:', 'eval(', 'exec(']
    question_lower = question.lower()
    for pattern in harmful_patterns:
        if pattern in question_lower:
            return False, "Invalid question format"
    return True, "Valid"

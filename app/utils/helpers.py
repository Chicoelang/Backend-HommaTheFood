"""
Helper functions for the application
"""
from datetime import datetime
from typing import Any, Dict

def format_datetime(dt: datetime) -> str:
    """Format datetime to ISO format string"""
    return dt.isoformat()

def success_response(data: Any, message: str = "Success") -> Dict:
    """Create a standardized success response"""
    return {
        "success": True,
        "message": message,
        "data": data
    }

def error_response(message: str, details: Any = None) -> Dict:
    """Create a standardized error response"""
    response = {
        "success": False,
        "message": message
    }
    if details:
        response["details"] = details
    return response

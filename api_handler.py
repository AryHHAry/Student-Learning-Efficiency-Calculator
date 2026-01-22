# API handler for future integrations

# Student Learning Efficiency Calculator

from datetime import datetime
from typing import Dict, Any, Optional
import json
from config import API_VERSION, API_RATE_LIMIT
from utils import (
    calculate_efficiency,
    calculate_current_performance,
    calculate_additional_time,
    calculate_burnout_risk,
    calculate_productivity,
    estimate_financial_impact,
    generate_recommendations,
    validate_inputs
)

class APIHandler:
    """Handler for API requests and responses"""
    
    def __init__(self):
        self.version = API_VERSION
        self.rate_limit = API_RATE_LIMIT
        self.request_log = []
    
    def process_calculation_request(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process calculation request
        
        Expected input:
        {
            "study_hours": float,
            "subject": str,
            "difficulty": str,
            "target_score": int,
            "age": int,
            "sleep_hours": float,
            "study_method": str,
            "retention_rate": int,
            "distraction_level": str
        }
        """
        try:
            # Validate inputs
            errors = validate_inputs(
                data.get("study_hours", 4),
                data.get("target_score", 85),
                data.get("age", 16),
                data.get("sleep_hours", 7.5)
            )
            
            if errors:
                return {
                    "status": "error",
                    "errors": errors,
                    "timestamp": datetime.now().isoformat()
                }
            
            # Extract parameters
            study_hours = data.get("study_hours", 4.0)
            difficulty = data.get("difficulty", "medium")
            target_score = data.get("target_score", 85)
            retention_rate = data.get("retention_rate", 70)
            distraction_level = data.get("distraction_level", "low")
            study_method = data.get("study_method", "active_recall")
            sleep_hours = data.get("sleep_hours", 7.5)
            
            # Perform calculations
            efficiency = calculate_efficiency(
                study_hours, retention_rate, difficulty, 
                distraction_level, study_method
            )
            current_performance = calculate_current_performance(efficiency)
            additional_time = calculate_additional_time(
                current_performance, target_score, difficulty
            )
            burnout_risk = calculate_burnout_risk(
                study_hours, sleep_hours, distraction_level
            )
            productivity = calculate_productivity(efficiency, study_hours)
            financial_impact = estimate_financial_impact(current_performance)
            recommendations = generate_recommendations(
                efficiency, burnout_risk, study_hours, 
                sleep_hours, distraction_level, study_method
            )
            
            # Log request (anonymized)
            self._log_request(data, efficiency, burnout_risk)
            
            # Return response
            return {
                "status": "success",
                "data": {
                    "efficiency": efficiency,
                    "current_performance": current_performance,
                    "additional_time_hours": additional_time,
                    "burnout_risk": burnout_risk,
                    "productivity_percentage": productivity,
                    "financial_impact": financial_impact,
                    "recommendations": recommendations
                },
                "metadata": {
                    "timestamp": datetime.now().isoformat(),
                    "api_version": self.version
                }
            }
            
        except Exception as e:
            return {
                "status": "error",
                "message": str(e),
                "timestamp": datetime.now().isoformat()
            }
    
    def _log_request(self, data: Dict, efficiency: float, burnout: float):
        """Log anonymized request for analytics"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "study_hours": data.get("study_hours"),
            "difficulty": data.get("difficulty"),
            "efficiency": efficiency,
            "burnout_risk": burnout,
            "subject": data.get("subject")
        }
        self.request_log.append(log_entry)
    
    def get_usage_statistics(self) -> Dict[str, Any]:
        """Get anonymized usage statistics"""
        if not self.request_log:
            return {"message": "No data available"}
        
        total_requests = len(self.request_log)
        avg_efficiency = sum(log["efficiency"] for log in self.request_log) / total_requests
        avg_burnout = sum(log["burnout_risk"] for log in self.request_log) / total_requests
        
        return {
            "total_requests": total_requests,
            "average_efficiency": round(avg_efficiency, 2),
            "average_burnout_risk": round(avg_burnout, 2),
            "period": {
                "start": self.request_log[0]["timestamp"],
                "end": self.request_log[-1]["timestamp"]
            }
        }
    
    def export_logs(self, filepath: str = "usage_logs.json"):
        """Export logs to JSON file"""
        with open(filepath, 'w') as f:
            json.dump(self.request_log, f, indent=2)
        return f"Logs exported to {filepath}"

# Example usage documentation
API_USAGE_EXAMPLE = """
# API Usage Example

## Endpoint: POST /api/v1/calculate

### Request:
```json
{
    "study_hours": 6.0,
    "subject": "Math",
    "difficulty": "hard",
    "target_score": 90,
    "age": 17,
    "sleep_hours": 8.0,
    "study_method": "active_recall",
    "retention_rate": 75,
    "distraction_level": "low"
}
```

### Response:
```json
{
    "status": "success",
    "data": {
        "efficiency": 5.2,
        "current_performance": 91.6,
        "additional_time_hours": 0.0,
        "burnout_risk": 2.5,
        "productivity_percentage": 86.7,
        "financial_impact": "$8,000 - $15,000",
        "recommendations": [
            "✅ Current approach looks balanced - maintain consistency!",
            "✨ Excellent efficiency! Maintain current study habits"
        ]
    },
    "metadata": {
        "timestamp": "2026-01-22T10:30:00",
        "api_version": "v1"
    }
}
```

### Error Response:
```json
{
    "status": "error",
    "errors": [
        "Study hours must be between 0.5 and 16.0"
    ],
    "timestamp": "2026-01-22T10:30:00"
}
```
"""
# API Documentation - Student Learning Efficiency Calculator

## Overview

This document describes the API structure for future integrations with the Student Learning Efficiency Calculator.

**Base URL**: `https://your-domain.com/api`  
**API Version**: v1  
**Authentication**: API Key (to be implemented)

---

## Endpoints

### 1. Calculate Efficiency

Calculate learning efficiency and related metrics.

**Endpoint**: `POST /api/v1/calculate`

**Request Headers**:
```
Content-Type: application/json
X-API-Key: your_api_key_here
```

**Request Body**:
```json
{
  "study_hours": 6.0,
  "subject": "Math",
  "difficulty": "medium",
  "target_score": 85,
  "age": 17,
  "sleep_hours": 7.5,
  "study_method": "active_recall",
  "retention_rate": 70,
  "distraction_level": "low"
}
```

**Parameters**:

| Parameter | Type | Required | Description | Valid Values |
|-----------|------|----------|-------------|--------------|
| study_hours | float | Yes | Daily study hours | 0.5 - 16.0 |
| subject | string | Yes | Study subject | Math, Science, Language, History, Arts, Other |
| difficulty | string | Yes | Difficulty level | easy, medium, hard |
| target_score | integer | Yes | Target score | 1 - 100 |
| age | integer | No | Student age | 10 - 25 |
| sleep_hours | float | No | Daily sleep hours | 3.0 - 12.0 |
| study_method | string | No | Study method | active_recall, passive_reading, spaced_repetition, practice_testing |
| retention_rate | integer | No | Retention rate percentage | 50 - 90 |
| distraction_level | string | No | Distraction level | low, medium, high |

**Success Response** (200 OK):
```json
{
  "status": "success",
  "data": {
    "efficiency": 4.8,
    "current_performance": 88.4,
    "additional_time_hours": 2.3,
    "burnout_risk": 3.2,
    "productivity_percentage": 80.0,
    "financial_impact": "$5,000 - $10,000",
    "recommendations": [
      "✅ Current approach looks balanced - maintain consistency!",
      "💤 Consider increasing sleep to 8 hours for optimal performance"
    ]
  },
  "metadata": {
    "timestamp": "2026-01-22T14:30:00Z",
    "api_version": "v1"
  }
}
```

**Error Response** (400 Bad Request):
```json
{
  "status": "error",
  "errors": [
    "Study hours must be between 0.5 and 16.0",
    "Target score must be between 1 and 100"
  ],
  "timestamp": "2026-01-22T14:30:00Z"
}
```

---

### 2. Get Usage Statistics

Retrieve anonymized usage statistics.

**Endpoint**: `GET /api/v1/statistics`

**Request Headers**:
```
X-API-Key: your_api_key_here
```

**Query Parameters**:
- `days` (optional): Number of days to analyze (default: 30)

**Success Response** (200 OK):
```json
{
  "status": "success",
  "data": {
    "total_requests": 1250,
    "average_efficiency": 4.2,
    "average_burnout_risk": 3.8,
    "period": {
      "start": "2025-12-23T00:00:00Z",
      "end": "2026-01-22T14:30:00Z"
    }
  },
  "metadata": {
    "timestamp": "2026-01-22T14:30:00Z",
    "api_version": "v1"
  }
}
```

---

### 3. Validate Input

Validate input parameters before calculation.

**Endpoint**: `POST /api/v1/validate`

**Request Body**:
```json
{
  "study_hours": 6.0,
  "target_score": 85,
  "age": 17,
  "sleep_hours": 7.5
}
```

**Success Response** (200 OK):
```json
{
  "status": "success",
  "valid": true,
  "message": "All inputs are valid"
}
```

**Error Response** (400 Bad Request):
```json
{
  "status": "error",
  "valid": false,
  "errors": [
    "Study hours must be between 0.5 and 16.0"
  ]
}
```

---

## Rate Limiting

- **Limit**: 100 requests per hour per API key
- **Headers**: 
  - `X-RateLimit-Limit`: Maximum requests allowed
  - `X-RateLimit-Remaining`: Requests remaining
  - `X-RateLimit-Reset`: Time when limit resets (Unix timestamp)

**Rate Limit Exceeded Response** (429 Too Many Requests):
```json
{
  "status": "error",
  "message": "Rate limit exceeded. Please try again later.",
  "retry_after": 1800
}
```

---

## Error Codes

| Code | Description |
|------|-------------|
| 200 | Success |
| 400 | Bad Request - Invalid input parameters |
| 401 | Unauthorized - Invalid or missing API key |
| 429 | Too Many Requests - Rate limit exceeded |
| 500 | Internal Server Error |

---

## Code Examples

### Python
```python
import requests

url = "https://your-domain.com/api/v1/calculate"
headers = {
    "Content-Type": "application/json",
    "X-API-Key": "your_api_key_here"
}
data = {
    "study_hours": 6.0,
    "subject": "Math",
    "difficulty": "medium",
    "target_score": 85,
    "retention_rate": 70,
    "distraction_level": "low"
}

response = requests.post(url, json=data, headers=headers)
result = response.json()

print(f"Efficiency: {result['data']['efficiency']}")
print(f"Recommendations: {result['data']['recommendations']}")
```

### JavaScript
```javascript
const url = 'https://your-domain.com/api/v1/calculate';
const data = {
  study_hours: 6.0,
  subject: 'Math',
  difficulty: 'medium',
  target_score: 85,
  retention_rate: 70,
  distraction_level: 'low'
};

fetch(url, {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'X-API-Key': 'your_api_key_here'
  },
  body: JSON.stringify(data)
})
.then(response => response.json())
.then(result => {
  console.log('Efficiency:', result.data.efficiency);
  console.log('Recommendations:', result.data.recommendations);
});
```

### cURL
```bash
curl -X POST https://your-domain.com/api/v1/calculate \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your_api_key_here" \
  -d '{
    "study_hours": 6.0,
    "subject": "Math",
    "difficulty": "medium",
    "target_score": 85,
    "retention_rate": 70,
    "distraction_level": "low"
  }'
```

---

## Webhook Support (Future)

Planned webhook support for:
- Daily efficiency reports
- Burnout risk alerts
- Performance milestone notifications

---

## Changelog

### v1.0.0 (2026-01-22)
- Initial API release
- Basic calculation endpoint
- Statistics endpoint
- Input validation

---

## Support

For API support or to request an API key:
- Email: aryhharyanto@proton.me
- Include use case and expected request volume

---

**Last Updated**: January 22, 2026
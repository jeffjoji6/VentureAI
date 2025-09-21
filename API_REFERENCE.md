# 📋 API Reference Card

## Base URL

```
https://startup-assessment-app-839200730659.us-central1.run.app
```

## Quick Integration Examples

### 1. Check Service Health

```bash
curl https://startup-assessment-app-839200730659.us-central1.run.app/health
```

### 2. Initiate Call (Python)

```python
from twilio.rest import Client

client = Client('your_account_sid', 'your_auth_token')
call = client.calls.create(
    to='+1234567890',
    from_='+0987654321',  # Your Twilio number
    url='https://startup-assessment-app-839200730659.us-central1.run.app/webhook/voice'
)
print(f"Call SID: {call.sid}")
```

### 3. Get All Conversations

```python
import requests

response = requests.get('https://startup-assessment-app-839200730659.us-central1.run.app/conversations')
conversations = response.json()['conversations']
print(f"Found {len(conversations)} conversations")
```

### 4. Get Specific Interview

```python
import requests

# Get conversation details
filename = "conversations/CA1234567890abcdef1234567890abcdef_20250919_200930.json"
response = requests.get(f'https://startup-assessment-app-839200730659.us-central1.run.app/conversations/{filename}')
interview_data = response.json()

# Process Q&A
for qa in interview_data['questions_and_answers']:
    print(f"Q: {qa['question']}")
    print(f"A: {qa['answer']}")
    print(f"Confidence: {qa['confidence']}")
    print("---")
```

### 5. Backend Integration Example

```python
import requests
from datetime import datetime

class StartupAssessmentClient:
    def __init__(self, base_url):
        self.base_url = base_url

    def initiate_interview(self, phone_number, twilio_client):
        """Initiate a startup assessment call"""
        call = twilio_client.calls.create(
            to=phone_number,
            from_=twilio_client.phone_number,
            url=f"{self.base_url}/webhook/voice"
        )
        return call.sid

    def get_interviews(self):
        """Get all completed interviews"""
        response = requests.get(f"{self.base_url}/conversations")
        return response.json()['conversations']

    def get_interview_details(self, filename):
        """Get detailed interview transcript"""
        response = requests.get(f"{self.base_url}/conversations/{filename}")
        return response.json()

    def get_interview_by_call_sid(self, call_sid):
        """Find interview by Twilio Call SID"""
        conversations = self.get_interviews()
        for conv in conversations:
            if call_sid in conv['filename']:
                return self.get_interview_details(conv['filename'])
        return None

# Usage
client = StartupAssessmentClient('https://startup-assessment-app-839200730659.us-central1.run.app')

# Get all interviews
interviews = client.get_interviews()
for interview in interviews:
    details = client.get_interview_details(interview['filename'])
    print(f"Interview completed: {details['end_time']}")
    print(f"Questions answered: {details['metadata']['total_questions']}")
```

## Endpoint Summary

| Method | Endpoint                    | Description                        |
| ------ | --------------------------- | ---------------------------------- |
| GET    | `/health`                   | Service health check               |
| POST   | `/webhook/voice`            | Twilio voice webhook (auto-called) |
| POST   | `/webhook/gather`           | Process user speech (auto-called)  |
| POST   | `/webhook/status`           | Call status updates (auto-called)  |
| GET    | `/conversations`            | List all interviews                |
| GET    | `/conversations/{filename}` | Get specific interview             |

## Data Models

### Interview Response

```json
{
  "call_sid": "CA1234567890abcdef1234567890abcdef",
  "start_time": "2025-09-19T20:05:00.000000",
  "end_time": "2025-09-19T20:15:30.000000",
  "questions_and_answers": [
    {
      "question": "What is your startup idea?",
      "answer": "My startup idea is...",
      "confidence": "0.95",
      "timestamp": "2025-09-19T20:05:30.000000"
    }
  ],
  "summary": "Assessment completed...",
  "metadata": {
    "total_questions": 10,
    "average_confidence": 0.92
  }
}
```

### Conversation List

```json
{
  "conversations": [
    {
      "filename": "conversations/CA123...json",
      "path": "gs://bucket/conversations/CA123...json",
      "created": "2025-09-19T20:09:30.123456Z",
      "size": 2048,
      "storage_type": "google_cloud_storage"
    }
  ]
}
```

## Error Handling

### Common HTTP Status Codes

- `200` - Success
- `404` - Conversation not found
- `500` - Internal server error

### Error Response Format

```json
{
  "error": "Error message description"
}
```

## Rate Limits

- No rate limiting currently implemented
- Consider implementing for production use
- Monitor usage in Google Cloud Console

## Authentication

- No authentication required for current endpoints
- Consider adding API key authentication for production

---

**💡 Pro Tip**: Use the health endpoint to verify service status before making calls or retrieving data.

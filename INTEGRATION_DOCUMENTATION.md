# 🚀 Startup Assessment AI Agent - Integration Documentation

## 📋 Project Overview

The **Startup Assessment AI Agent** is a voice-based interview system that conducts automated startup assessments via phone calls. It uses Twilio for voice communication, Google Cloud AI services for processing, and Google Cloud Storage for permanent data persistence.

### 🎯 Key Features

- **Voice-Based Interviews**: Conducts 10-question startup assessments via phone calls
- **Google Cloud AI Integration**: Uses Vertex AI, Natural Language API, and Text-to-Speech
- **Permanent Storage**: All conversations stored in Google Cloud Storage
- **RESTful API**: Complete API for managing calls and retrieving transcripts
- **Scalable Architecture**: Deployed on Google Cloud Run with auto-scaling

### 🏗️ Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────────┐
│   Twilio Voice  │───▶│  Google Cloud    │───▶│  Google Cloud       │
│   (Phone Calls) │    │  Run (Flask API) │    │  Storage (Data)     │
└─────────────────┘    └──────────────────┘    └─────────────────────┘
                              │
                              ▼
                       ┌──────────────────┐
                       │  Google Cloud    │
                       │  AI Services     │
                       │  (Vertex AI,     │
                       │   NLP, TTS)      │
                       └──────────────────┘
```

## 🚀 Quick Start

### Prerequisites

- Google Cloud Platform account with billing enabled
- Twilio account with phone number
- Python 3.11+
- Google Cloud CLI installed

### 1. Clone and Setup

```bash
git clone <repository-url>
cd chat2.0
pip install -r requirements.txt
```

### 2. Environment Configuration

Create a `.env` file based on `env.example`:

```bash
# Twilio Configuration
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_PHONE_NUMBER=your_twilio_phone_number

# Google Cloud Configuration
GOOGLE_CLOUD_PROJECT_ID=your_google_cloud_project_id
GOOGLE_CLOUD_LOCATION=us-central1
GOOGLE_APPLICATION_CREDENTIALS=path_to_your_service_account_key.json
GOOGLE_CLOUD_BUCKET_NAME=your_project_id_startup_assessments

# Flask Configuration
FLASK_ENV=production
FLASK_DEBUG=False
SECRET_KEY=your-secret-key
```

### 3. Google Cloud Setup

```bash
# Authenticate with Google Cloud
gcloud auth login
gcloud config set project YOUR_PROJECT_ID

# Enable required APIs
gcloud services enable aiplatform.googleapis.com
gcloud services enable language.googleapis.com
gcloud services enable texttospeech.googleapis.com
gcloud services enable speech.googleapis.com
gcloud services enable storage.googleapis.com
gcloud services enable run.googleapis.com
gcloud services enable cloudbuild.googleapis.com

# Create service account
gcloud iam service-accounts create startup-assessment-sa \
    --display-name="Startup Assessment Service Account"

# Grant necessary permissions
gcloud projects add-iam-policy-binding YOUR_PROJECT_ID \
    --member="serviceAccount:startup-assessment-sa@YOUR_PROJECT_ID.iam.gserviceaccount.com" \
    --role="roles/aiplatform.user"

gcloud projects add-iam-policy-binding YOUR_PROJECT_ID \
    --member="serviceAccount:startup-assessment-sa@YOUR_PROJECT_ID.iam.gserviceaccount.com" \
    --role="roles/storage.admin"

# Create and download service account key
gcloud iam service-accounts keys create gcp-credentials.json \
    --iam-account=startup-assessment-sa@YOUR_PROJECT_ID.iam.gserviceaccount.com
```

### 4. Deploy to Google Cloud Run

```bash
# Deploy using Cloud Build
gcloud builds submit --config cloudbuild.yaml

# Make service publicly accessible
gcloud run services add-iam-policy-binding startup-assessment-app \
    --member=allUsers \
    --role=roles/run.invoker \
    --region=us-central1
```

## 📚 API Documentation

### Base URL

```
https://startup-assessment-app-839200730659.us-central1.run.app
```

### Authentication

No authentication required for public endpoints.

### Endpoints

#### 1. Health Check

**GET** `/health`

Check service status and configuration.

**Response:**

```json
{
  "status": "healthy",
  "timestamp": "2025-09-19T20:09:28.556717",
  "version": "robust-cloud",
  "features": [
    "Voice Assessment",
    "Question Flow",
    "Google Cloud Storage",
    "Local Fallback"
  ],
  "storage": "Google Cloud Storage",
  "cloud_service_available": true
}
```

#### 2. Initiate Call

**POST** `/webhook/voice`

Twilio webhook endpoint for incoming calls. This is called automatically by Twilio when a call is initiated.

**Request Body (Twilio Form Data):**

```
CallSid=CA1234567890abcdef1234567890abcdef
From=%2B1234567890
To=%2B0987654321
```

**Response:**
TwiML XML response that starts the interview process.

#### 3. Process User Response

**POST** `/webhook/gather`

Processes user speech responses during the interview.

**Request Body (Twilio Form Data):**

```
CallSid=CA1234567890abcdef1234567890abcdef
SpeechResult=My startup idea is to solve...
Confidence=0.95
```

**Response:**
TwiML XML response with next question or completion message.

#### 4. Call Status Updates

**POST** `/webhook/status`

Receives call status updates from Twilio.

**Request Body (Twilio Form Data):**

```
CallSid=CA1234567890abcdef1234567890abcdef
CallStatus=completed
```

**Response:**

```
OK
```

#### 5. List All Conversations

**GET** `/conversations`

Retrieve list of all completed interviews.

**Response:**

```json
{
  "conversations": [
    {
      "filename": "conversations/CA1234567890abcdef1234567890abcdef_20250919_200930.json",
      "path": "gs://your-bucket/conversations/CA1234567890abcdef1234567890abcdef_20250919_200930.json",
      "created": "2025-09-19T20:09:30.123456Z",
      "size": 2048,
      "storage_type": "google_cloud_storage"
    }
  ]
}
```

#### 6. Get Specific Conversation

**GET** `/conversations/{filename}`

Retrieve detailed transcript of a specific interview.

**Parameters:**

- `filename`: The filename from the conversations list

**Response:**

```json
{
  "call_sid": "CA1234567890abcdef1234567890abcdef",
  "start_time": "2025-09-19T20:05:00.000000",
  "end_time": "2025-09-19T20:15:30.000000",
  "questions_and_answers": [
    {
      "question": "What is your startup idea and what problem does it solve?",
      "answer": "My startup idea is to create an AI-powered platform that helps small businesses automate their customer service through intelligent chatbots.",
      "confidence": "0.95",
      "timestamp": "2025-09-19T20:05:30.000000"
    }
  ],
  "summary": "Startup Assessment completed for call CA1234567890abcdef1234567890abcdef. Total questions answered: 10. Assessment completed at 2025-09-19T20:15:30.000000.",
  "metadata": {
    "total_questions": 10,
    "average_confidence": 0.92,
    "assessment_timestamp": "2025-09-19T20:15:30.000000"
  },
  "stored_at": "2025-09-19T20:15:35.000000",
  "storage_location": "gs://your-bucket/conversations/CA1234567890abcdef1234567890abcdef_20250919_200930.json"
}
```

## 🔧 Integration Guide

### For Backend Integration

#### 1. Initiate Calls Programmatically

```python
import requests
from twilio.rest import Client

# Initialize Twilio client
client = Client(account_sid, auth_token)

# Initiate call
call = client.calls.create(
    to='+1234567890',
    from_='+0987654321',
    url='https://startup-assessment-app-839200730659.us-central1.run.app/webhook/voice',
    status_callback='https://startup-assessment-app-839200730659.us-central1.run.app/webhook/status',
    status_callback_event=['initiated', 'ringing', 'answered', 'completed'],
    status_callback_method='POST'
)

print(f"Call initiated: {call.sid}")
```

#### 2. Retrieve Interview Results

```python
import requests

# Get all conversations
response = requests.get('https://startup-assessment-app-839200730659.us-central1.run.app/conversations')
conversations = response.json()['conversations']

# Get specific conversation details
for conv in conversations:
    filename = conv['filename']
    details_response = requests.get(f'https://startup-assessment-app-839200730659.us-central1.run.app/conversations/{filename}')
    conversation_data = details_response.json()

    # Process the interview data
    for qa in conversation_data['questions_and_answers']:
        print(f"Q: {qa['question']}")
        print(f"A: {qa['answer']}")
        print(f"Confidence: {qa['confidence']}")
        print("---")
```

#### 3. Webhook Integration

If you want to receive real-time updates when interviews complete:

```python
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/your-webhook-endpoint', methods=['POST'])
def handle_interview_complete():
    # This would be called by your system when an interview completes
    call_sid = request.json.get('call_sid')

    # Fetch the completed interview
    response = requests.get(f'https://startup-assessment-app-839200730659.us-central1.run.app/conversations')
    conversations = response.json()['conversations']

    # Find the specific conversation
    for conv in conversations:
        if call_sid in conv['filename']:
            # Get full details
            details_response = requests.get(f'https://startup-assessment-app-839200730659.us-central1.run.app/conversations/{conv["filename"]}')
            interview_data = details_response.json()

            # Process and store in your database
            process_interview_data(interview_data)
            break

    return jsonify({'status': 'processed'})
```

## 📊 Data Structure

### Interview Questions (Fixed Set)

1. "What is your startup idea and what problem does it solve?"
2. "Who is your target market and how big is the opportunity?"
3. "What makes your solution unique compared to existing alternatives?"
4. "How do you plan to monetize your business?"
5. "What is your go-to-market strategy?"
6. "Who are your key team members and what are their backgrounds?"
7. "What funding have you raised so far and what are your future funding plans?"
8. "What are your key metrics and how do you measure success?"
9. "What are the biggest challenges you're facing right now?"
10. "Where do you see your company in 5 years?"

### Response Data Format

Each response includes:

- **Question**: The exact question asked
- **Answer**: Speech-to-text transcription of user's response
- **Confidence**: Speech recognition confidence score (0.0-1.0)
- **Timestamp**: When the response was given

## 🛠️ Customization

### Adding Custom Questions

Edit `app_robust.py` and modify the `STARTUP_QUESTIONS` list:

```python
STARTUP_QUESTIONS = [
    "Your custom question 1?",
    "Your custom question 2?",
    # ... add more questions
]
```

### Modifying Voice Settings

Change the voice in TwiML responses:

```python
response.say("Your message", voice='alice')  # Options: alice, man, woman
```

### Adding Custom Analysis

Extend the `save_conversation` function to add custom analysis:

```python
def save_conversation(call_sid, conversation_data):
    # ... existing code ...

    # Add custom analysis
    conversation_record['custom_analysis'] = {
        'sentiment_score': analyze_sentiment(conversation_data),
        'key_themes': extract_key_themes(conversation_data),
        'risk_assessment': assess_risks(conversation_data)
    }

    # ... rest of function ...
```

## 🔒 Security Considerations

1. **Environment Variables**: Never commit `.env` files or service account keys
2. **Twilio Webhooks**: Validate Twilio signatures for production use
3. **Rate Limiting**: Implement rate limiting for API endpoints
4. **Data Privacy**: Ensure compliance with data protection regulations
5. **Access Control**: Consider adding authentication for sensitive endpoints

## 📈 Monitoring and Logging

### Health Monitoring

```bash
# Check service health
curl https://startup-assessment-app-839200730659.us-central1.run.app/health
```

### View Logs

```bash
# View Cloud Run logs
gcloud logs read --service=startup-assessment-app --limit=50
```

### Metrics

Monitor these key metrics:

- Call completion rate
- Average interview duration
- Speech recognition confidence scores
- API response times
- Error rates

## 🚨 Troubleshooting

### Common Issues

1. **Service Not Responding**

   - Check Cloud Run service status
   - Verify environment variables
   - Check logs for errors

2. **Calls Not Connecting**

   - Verify Twilio credentials
   - Check webhook URL configuration
   - Ensure service is publicly accessible

3. **Speech Recognition Issues**

   - Check audio quality
   - Verify Google Cloud Speech API is enabled
   - Review confidence scores in transcripts

4. **Storage Issues**
   - Verify Google Cloud Storage permissions
   - Check bucket exists and is accessible
   - Review service account permissions

### Debug Commands

```bash
# Test webhook endpoint
curl -X POST https://startup-assessment-app-839200730659.us-central1.run.app/webhook/voice \
  -d "CallSid=test123&From=%2B1234567890&To=%2B0987654321"

# Check conversations
curl https://startup-assessment-app-839200730659.us-central1.run.app/conversations

# View service details
gcloud run services describe startup-assessment-app --region=us-central1
```

## 📞 Support

For technical support or questions:

- Check the logs first: `gcloud logs read --service=startup-assessment-app`
- Review the API responses for error messages
- Ensure all environment variables are correctly set
- Verify Google Cloud and Twilio account configurations

---

**Ready to integrate?** Start with the Quick Start guide and use the API documentation to build your integration. The system is designed to be backend-agnostic and can work with any programming language that supports HTTP requests.

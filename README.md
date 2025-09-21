# Startup Assessment AI Agent

A voice-enabled AI agent that conducts startup assessments through Twilio phone calls, processes responses with AI, and stores everything in Google Cloud with transcription capabilities.

## Features

- **Voice-based Assessment**: Conducts startup interviews via Twilio phone calls
- **AI-Powered Analysis**: Uses OpenAI to analyze responses and generate insights
- **Cloud Storage**: Stores all conversations and transcriptions in Google Cloud Storage
- **Speech-to-Text**: Transcribes calls using Google Cloud Speech-to-Text
- **Scalable Architecture**: Deployable on Google Cloud Run

## Architecture

```
User calls Twilio number → Twilio webhook → Flask app → AI Agent → Google Cloud Storage
                                    ↓
                            Transcription Service → Google Cloud Storage
```

## Prerequisites

1. **Twilio Account**: Get Account SID, Auth Token, and Phone Number
2. **Google Cloud Project**: Enable Cloud Storage and Speech-to-Text APIs
3. **OpenAI API Key**: For AI analysis and summarization
4. **Python 3.11+**: For local development

## Setup Instructions

### 1. Clone and Install Dependencies

```bash
git clone <your-repo>
cd chat2.0
pip install -r requirements.txt
```

### 2. Environment Configuration

Copy the example environment file and fill in your credentials:

```bash
cp env.example .env
```

Edit `.env` with your actual values:

```env
# Twilio Configuration
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_PHONE_NUMBER=your_twilio_phone_number

# Google Cloud Configuration
GOOGLE_CLOUD_PROJECT_ID=your_google_cloud_project_id
GOOGLE_APPLICATION_CREDENTIALS=path_to_your_service_account_key.json

# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key

# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True
```

### 3. Google Cloud Setup

1. **Create a Google Cloud Project**:

   ```bash
   gcloud projects create your-project-id
   gcloud config set project your-project-id
   ```

2. **Enable Required APIs**:

   ```bash
   gcloud services enable storage.googleapis.com
   gcloud services enable speech.googleapis.com
   gcloud services enable run.googleapis.com
   gcloud services enable cloudbuild.googleapis.com
   ```

3. **Create Service Account**:

   ```bash
   gcloud iam service-accounts create startup-assessment-sa
   gcloud projects add-iam-policy-binding your-project-id \
     --member="serviceAccount:startup-assessment-sa@your-project-id.iam.gserviceaccount.com" \
     --role="roles/storage.admin"
   gcloud projects add-iam-policy-binding your-project-id \
     --member="serviceAccount:startup-assessment-sa@your-project-id.iam.gserviceaccount.com" \
     --role="roles/speech.admin"
   ```

4. **Download Service Account Key**:
   ```bash
   gcloud iam service-accounts keys create service-account-key.json \
     --iam-account=startup-assessment-sa@your-project-id.iam.gserviceaccount.com
   ```

### 4. Twilio Setup

1. **Configure Webhook URL**: Set your webhook URL to `https://your-domain.com/webhook/voice`
2. **Set HTTP Method**: POST
3. **Configure Status Callback**: `https://your-domain.com/webhook/status`

### 5. Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

The app will be available at `http://localhost:5000`

### 6. Deployment to Google Cloud Run

#### Option A: Using Cloud Build (Recommended)

```bash
# Submit build to Cloud Build
gcloud builds submit --config cloudbuild.yaml

# The app will be automatically deployed to Cloud Run
```

#### Option B: Manual Deployment

```bash
# Build and push container
docker build -t gcr.io/your-project-id/startup-assessment-app .
docker push gcr.io/your-project-id/startup-assessment-app

# Deploy to Cloud Run
gcloud run deploy startup-assessment-app \
  --image gcr.io/your-project-id/startup-assessment-app \
  --region us-central1 \
  --platform managed \
  --allow-unauthenticated \
  --port 8080 \
  --memory 1Gi \
  --cpu 1 \
  --max-instances 10 \
  --set-env-vars GOOGLE_CLOUD_PROJECT_ID=your-project-id
```

## Usage

1. **Make a Call**: Call your Twilio phone number
2. **Answer Questions**: The AI agent will ask 10 startup-related questions
3. **Get Analysis**: Responses are analyzed and stored in Google Cloud
4. **Access Data**: View stored conversations and transcriptions in Google Cloud Storage

## API Endpoints

- `POST /webhook/voice` - Handles incoming Twilio calls
- `POST /webhook/gather` - Processes user responses
- `POST /webhook/status` - Handles call status updates
- `GET /health` - Health check endpoint

## Data Storage

### Conversation Data Structure

```json
{
  "call_sid": "CA1234567890",
  "start_time": "2024-01-01T10:00:00Z",
  "end_time": "2024-01-01T10:15:00Z",
  "questions_and_answers": [
    {
      "question": "What is your startup idea?",
      "answer": "We're building an AI-powered...",
      "confidence": "0.95",
      "timestamp": "2024-01-01T10:01:00Z"
    }
  ],
  "ai_summary": "This startup shows strong potential...",
  "metadata": {
    "total_questions": 10,
    "average_confidence": 0.92
  }
}
```

### Storage Locations

- **Conversations**: `gs://your-bucket/conversations/`
- **Transcriptions**: `gs://your-bucket/transcriptions/`

## Customization

### Adding New Questions

Edit the `STARTUP_QUESTIONS` list in `config.py`:

```python
STARTUP_QUESTIONS = [
    "Your custom question here?",
    # ... existing questions
]
```

### Modifying AI Analysis

Update the prompts in `services/ai_agent.py` to change how the AI analyzes responses.

### Changing Voice Settings

Modify the TwiML voice parameters in `app.py`:

```python
response.say("Your message", voice='alice', language='en-US')
```

## Monitoring and Logging

- **Application Logs**: Available in Google Cloud Run logs
- **Storage Metrics**: Monitor in Google Cloud Storage
- **Call Analytics**: Available in Twilio Console

## Security Considerations

1. **Environment Variables**: Never commit `.env` files
2. **Service Account Keys**: Store securely and rotate regularly
3. **API Keys**: Use least-privilege access
4. **Webhook Security**: Consider adding webhook signature verification

## Troubleshooting

### Common Issues

1. **Twilio Webhook Not Working**: Check URL is accessible and returns valid TwiML
2. **Google Cloud Authentication**: Verify service account key path and permissions
3. **OpenAI API Errors**: Check API key and rate limits
4. **Transcription Failures**: Ensure audio format is supported

### Debug Mode

Enable debug mode by setting `FLASK_DEBUG=True` in your environment variables.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

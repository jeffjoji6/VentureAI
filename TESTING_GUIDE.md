# 🚀 Startup Assessment AI Agent - Testing & Deployment Guide

## 📋 Prerequisites

Before testing and deploying, ensure you have:

1. **Twilio Account** with:

   - Account SID
   - Auth Token
   - Phone Number

2. **Google Cloud Project** with:

   - Project ID
   - Service Account Key
   - APIs enabled (Storage, Speech-to-Text, Cloud Run)

3. **OpenAI API Key**

## 🧪 Local Testing

### 1. Start the Local Server

```bash
# Activate virtual environment
source venv/bin/activate

# Run local version (without Google Cloud dependencies)
python app_local.py
```

The server will start on `http://localhost:5000`

### 2. Test Health Endpoint

```bash
curl http://localhost:5000/health
```

Expected response:

```json
{
  "status": "healthy",
  "timestamp": "2025-09-19T22:17:38.493372"
}
```

### 3. Test Twilio Webhook (Using ngrok)

For local testing with Twilio, you need to expose your local server:

```bash
# Install ngrok
brew install ngrok  # On macOS
# or download from https://ngrok.com/

# Expose local server
ngrok http 5000
```

This will give you a public URL like `https://abc123.ngrok.io`

### 4. Configure Twilio Webhook

1. Go to [Twilio Console](https://console.twilio.com/)
2. Navigate to Phone Numbers → Manage → Active Numbers
3. Click on your phone number
4. Set webhook URL to: `https://your-ngrok-url.ngrok.io/webhook/voice`
5. Set HTTP method to: `POST`
6. Set status callback to: `https://your-ngrok-url.ngrok.io/webhook/status`

### 5. Test Phone Call

1. Call your Twilio phone number
2. You should hear: "Hello! Welcome to the startup assessment call..."
3. Say "Yes" or "Ready" to begin
4. Answer the 10 startup questions
5. Check the `conversations/` folder for saved responses

### 6. View Saved Conversations

```bash
# List all conversations
curl http://localhost:5000/conversations

# View a specific conversation file
cat conversations/CA1234567890_20240919_221738.json
```

## ☁️ Google Cloud Deployment

### 1. Set Up Google Cloud

```bash
# Install Google Cloud CLI
curl https://sdk.cloud.google.com | bash
exec -l $SHELL

# Login and set project
gcloud auth login
gcloud config set project YOUR_PROJECT_ID

# Enable required APIs
gcloud services enable storage.googleapis.com
gcloud services enable speech.googleapis.com
gcloud services enable run.googleapis.com
gcloud services enable cloudbuild.googleapis.com
```

### 2. Create Service Account

```bash
# Create service account
gcloud iam service-accounts create startup-assessment-sa

# Grant permissions
gcloud projects add-iam-policy-binding YOUR_PROJECT_ID \
  --member="serviceAccount:startup-assessment-sa@YOUR_PROJECT_ID.iam.gserviceaccount.com" \
  --role="roles/storage.admin"

gcloud projects add-iam-policy-binding YOUR_PROJECT_ID \
  --member="serviceAccount:startup-assessment-sa@YOUR_PROJECT_ID.iam.gserviceaccount.com" \
  --role="roles/speech.admin"

# Create and download key
gcloud iam service-accounts keys create service-account-key.json \
  --iam-account=startup-assessment-sa@YOUR_PROJECT_ID.iam.gserviceaccount.com
```

### 3. Update Environment Variables

Edit your `.env` file:

```env
# Google Cloud Configuration
GOOGLE_CLOUD_PROJECT_ID=your-actual-project-id
GOOGLE_APPLICATION_CREDENTIALS=./service-account-key.json
GOOGLE_CLOUD_BUCKET_NAME=your-project-id-startup-assessments
```

### 4. Deploy to Google Cloud Run

```bash
# Submit build to Cloud Build
gcloud builds submit --config cloudbuild.yaml

# Or deploy manually
docker build -t gcr.io/YOUR_PROJECT_ID/startup-assessment-app .
docker push gcr.io/YOUR_PROJECT_ID/startup-assessment-app

gcloud run deploy startup-assessment-app \
  --image gcr.io/YOUR_PROJECT_ID/startup-assessment-app \
  --region us-central1 \
  --platform managed \
  --allow-unauthenticated \
  --port 8080 \
  --memory 1Gi \
  --cpu 1 \
  --max-instances 10 \
  --set-env-vars GOOGLE_CLOUD_PROJECT_ID=YOUR_PROJECT_ID
```

### 5. Get Deployment URL

After deployment, you'll get a URL like:
`https://startup-assessment-app-abc123-uc.a.run.app`

### 6. Update Twilio Webhook

Update your Twilio webhook URL to point to the deployed service:

- Webhook URL: `https://your-deployed-url.run.app/webhook/voice`
- Status Callback: `https://your-deployed-url.run.app/webhook/status`

## 🔍 Testing the Deployed Application

### 1. Health Check

```bash
curl https://your-deployed-url.run.app/health
```

### 2. Test Phone Call

1. Call your Twilio phone number
2. Complete the startup assessment
3. Check Google Cloud Storage for saved conversations

### 3. View Stored Data

```bash
# List conversations in Google Cloud Storage
gsutil ls gs://your-bucket-name/conversations/

# Download a conversation
gsutil cp gs://your-bucket-name/conversations/CA1234567890_20240919_221738.json .
```

## 🐛 Troubleshooting

### Common Issues

1. **Twilio Webhook Not Working**

   - Check URL is accessible
   - Verify webhook returns valid TwiML
   - Check Twilio logs in console

2. **Google Cloud Authentication Errors**

   - Verify service account key path
   - Check IAM permissions
   - Ensure APIs are enabled

3. **OpenAI API Errors**

   - Verify API key is correct
   - Check rate limits
   - Ensure sufficient credits

4. **Deployment Failures**
   - Check Cloud Build logs
   - Verify Dockerfile syntax
   - Ensure all dependencies are installed

### Debug Commands

```bash
# Check local app logs
tail -f app.log

# Check Google Cloud Run logs
gcloud logs read --service=startup-assessment-app --limit=50

# Test Twilio webhook locally
curl -X POST http://localhost:5000/webhook/voice \
  -d "CallSid=CA1234567890&From=%2B1234567890&To=%2B0987654321"

# Test conversation storage
curl http://localhost:5000/conversations
```

## 📊 Monitoring

### Key Metrics to Monitor

1. **Call Volume**: Number of calls per day
2. **Completion Rate**: Percentage of completed assessments
3. **Response Quality**: Average confidence scores
4. **Storage Usage**: Google Cloud Storage consumption
5. **API Costs**: OpenAI and Google Cloud API usage

### Logs to Watch

- Twilio call logs
- Google Cloud Run logs
- OpenAI API usage
- Storage access logs

## 🚀 Production Considerations

1. **Security**

   - Use environment variables for secrets
   - Enable webhook signature verification
   - Implement rate limiting

2. **Scalability**

   - Set appropriate Cloud Run limits
   - Use Cloud SQL for conversation storage
   - Implement caching for AI responses

3. **Monitoring**

   - Set up Cloud Monitoring alerts
   - Track API usage and costs
   - Monitor call quality metrics

4. **Backup**
   - Regular backups of conversation data
   - Version control for code changes
   - Disaster recovery plan

## 📞 Support

If you encounter issues:

1. Check the logs first
2. Verify all environment variables
3. Test individual components
4. Review the troubleshooting section
5. Check Google Cloud and Twilio documentation

Happy testing! 🎉

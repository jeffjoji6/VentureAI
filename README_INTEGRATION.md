# 🚀 Startup Assessment AI Agent

> **Voice-based startup interview system with Google Cloud AI and permanent storage**

## 📖 Documentation Overview

This project provides a complete voice-based startup assessment system that conducts automated interviews via phone calls. Here's what your friend needs to integrate it:

### 📚 Documentation Files

1. **[INTEGRATION_DOCUMENTATION.md](./INTEGRATION_DOCUMENTATION.md)** - Complete integration guide

   - Project overview and architecture
   - Step-by-step setup instructions
   - Full API documentation
   - Code examples for backend integration

2. **[DEPLOYMENT_GUIDE.md](./DEPLOYMENT_GUIDE.md)** - Quick deployment steps

   - Prerequisites checklist
   - One-command deployment
   - Verification steps
   - Troubleshooting guide

3. **[API_REFERENCE.md](./API_REFERENCE.md)** - Quick API reference
   - Endpoint summary
   - Code examples
   - Data models
   - Error handling

## 🎯 What This System Does

- **Conducts 10-question startup interviews** via phone calls
- **Uses Google Cloud AI** for speech processing and analysis
- **Stores all conversations permanently** in Google Cloud Storage
- **Provides RESTful API** for retrieving interview data
- **Scales automatically** on Google Cloud Run

## 🚀 Quick Start for Integration

### 1. Deploy the System

```bash
# Follow the deployment guide
gcloud builds submit --config cloudbuild.yaml
```

### 2. Initiate a Call

```python
from twilio.rest import Client

client = Client('your_account_sid', 'your_auth_token')
call = client.calls.create(
    to='+1234567890',
    from_='+0987654321',
    url='https://startup-assessment-app-839200730659.us-central1.run.app/webhook/voice'
)
```

### 3. Retrieve Interview Data

```python
import requests

# Get all interviews
response = requests.get('https://startup-assessment-app-839200730659.us-central1.run.app/conversations')
interviews = response.json()['conversations']

# Get specific interview details
for interview in interviews:
    details = requests.get(f'https://startup-assessment-app-839200730659.us-central1.run.app/conversations/{interview["filename"]}')
    data = details.json()
    print(f"Interview completed: {data['end_time']}")
```

## 🏗️ Architecture

```
Phone Call → Twilio → Google Cloud Run → Google Cloud AI → Google Cloud Storage
                ↓
            Your Backend ← REST API ← Interview Data
```

## 📊 Key Features

- ✅ **Voice-based interviews** with 10 startup questions
- ✅ **Google Cloud AI integration** (Vertex AI, NLP, Text-to-Speech)
- ✅ **Permanent storage** in Google Cloud Storage
- ✅ **RESTful API** for data retrieval
- ✅ **Auto-scaling** on Google Cloud Run
- ✅ **Real-time speech recognition**
- ✅ **Complete conversation transcripts**

## 🔧 Integration Options

### Option 1: Direct API Integration

- Use the REST API endpoints to retrieve interview data
- Integrate with your existing backend systems
- No code changes needed to the assessment system

### Option 2: Webhook Integration

- Set up webhooks to receive real-time notifications
- Process interviews as they complete
- Customize the interview flow if needed

### Option 3: Custom Deployment

- Deploy your own instance with custom questions
- Modify the interview flow for your specific needs
- Add custom analysis and reporting

## 💰 Cost Considerations

- **Google Cloud Run**: ~$0.40 per million requests
- **Google Cloud Storage**: ~$0.020 per GB per month
- **Twilio**: ~$0.02 per minute for calls
- **Google Cloud AI**: Pay per API call

## 🛡️ Security & Compliance

- All data stored in Google Cloud Storage (encrypted at rest)
- No authentication required (can be added for production)
- GDPR/CCPA compliant data handling
- Service account-based authentication

## 📞 Support

- Check the [troubleshooting section](./INTEGRATION_DOCUMENTATION.md#troubleshooting) in the integration docs
- Review logs: `gcloud logs read --service=startup-assessment-app`
- Test endpoints: `curl https://startup-assessment-app-839200730659.us-central1.run.app/health`

## 🎉 Ready to Integrate?

1. **Start with**: [DEPLOYMENT_GUIDE.md](./DEPLOYMENT_GUIDE.md) for quick setup
2. **Then read**: [INTEGRATION_DOCUMENTATION.md](./INTEGRATION_DOCUMENTATION.md) for complete details
3. **Reference**: [API_REFERENCE.md](./API_REFERENCE.md) for quick API lookups

---

**Your friend can now integrate this system into their backend and start conducting automated startup assessments!** 🚀

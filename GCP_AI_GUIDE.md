# 🚀 Startup Assessment AI Agent - Google Cloud AI Edition

## 🎯 **Optimized for Google Cloud with 300 Credits**

This version leverages Google Cloud's powerful AI services instead of external APIs, making it more cost-effective and integrated with your GCP credits.

## ☁️ **Google Cloud AI Services Used**

### **Core AI Services:**

- **Vertex AI** - Text generation and analysis
- **Natural Language API** - Sentiment analysis and entity extraction
- **Text-to-Speech API** - Voice synthesis
- **Speech-to-Text API** - Voice transcription
- **Cloud Storage** - Data persistence

### **Cost Optimization:**

- All AI processing uses your GCP credits
- No external API costs (OpenAI, etc.)
- Integrated billing and monitoring
- Scalable pricing based on usage

## 🚀 **Quick Start with Google Cloud AI**

### **1. Automated Setup (Recommended)**

```bash
# Run the automated setup script
./setup_gcp.sh
```

This script will:

- ✅ Install all dependencies
- ✅ Set up Google Cloud project
- ✅ Enable required APIs
- ✅ Create service account with permissions
- ✅ Configure storage bucket
- ✅ Test the setup

### **2. Manual Setup**

```bash
# Install dependencies
pip install -r requirements.txt

# Configure environment
cp env.example .env
# Edit .env with your credentials

# Enable Google Cloud APIs
gcloud services enable aiplatform.googleapis.com
gcloud services enable language.googleapis.com
gcloud services enable texttospeech.googleapis.com
gcloud services enable speech.googleapis.com
gcloud services enable storage.googleapis.com
```

## 🧪 **Testing the Google Cloud AI Version**

### **1. Test Setup**

```bash
# Test Google Cloud AI integration
python test_setup_gcp.py
```

### **2. Run Locally**

```bash
# Start the Google Cloud AI version
python app_gcp.py
```

### **3. Test Webhooks**

```bash
# Test all endpoints
python test_webhook.py
```

## 📊 **Enhanced Features with Google Cloud AI**

### **1. Advanced AI Analysis**

- **Sentiment Analysis**: Real-time emotion detection
- **Entity Extraction**: Identify key business terms
- **Investment Scoring**: AI-powered startup evaluation
- **Risk Assessment**: Automated risk factor analysis

### **2. Comprehensive Reporting**

- **Startup Potential Analysis**: Multi-dimensional evaluation
- **Market Opportunity Assessment**: AI-driven market analysis
- **Team Strength Evaluation**: Automated team assessment
- **Funding Recommendations**: AI-powered investment advice

### **3. Voice Capabilities**

- **High-Quality Speech Synthesis**: Google's advanced TTS
- **Accurate Transcription**: Google's Speech-to-Text
- **Speaker Diarization**: Identify different speakers
- **Confidence Scoring**: Quality metrics for each response

## 💰 **Cost Estimation with 300 GCP Credits**

### **Per Call Costs (Approximate):**

- **Vertex AI Text Generation**: ~$0.01-0.05
- **Natural Language API**: ~$0.001-0.01
- **Speech-to-Text**: ~$0.006 per minute
- **Text-to-Speech**: ~$0.004 per 1K characters
- **Cloud Storage**: ~$0.001 per GB

### **Total per Assessment Call**: ~$0.05-0.15

### **Estimated Calls with 300 Credits**: 2,000-6,000 calls

## 🔧 **Configuration**

### **Environment Variables (.env)**

```env
# Twilio Configuration
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_PHONE_NUMBER=your_twilio_phone_number

# Google Cloud Configuration
GOOGLE_CLOUD_PROJECT_ID=your_project_id
GOOGLE_CLOUD_LOCATION=us-central1
GOOGLE_APPLICATION_CREDENTIALS=./service-account-key.json
GOOGLE_CLOUD_BUCKET_NAME=your_project_id_startup_assessments
```

### **Required Google Cloud Permissions**

- `roles/aiplatform.user` - Vertex AI access
- `roles/storage.admin` - Cloud Storage access
- `roles/speech.admin` - Speech API access
- `roles/language.admin` - Natural Language API access

## 🚀 **Deployment**

### **1. Deploy to Google Cloud Run**

```bash
# Deploy with Cloud Build
gcloud builds submit --config cloudbuild.yaml
```

### **2. Manual Deployment**

```bash
# Build and push container
docker build -t gcr.io/PROJECT_ID/startup-assessment-app .
docker push gcr.io/PROJECT_ID/startup-assessment-app

# Deploy to Cloud Run
gcloud run deploy startup-assessment-app \
  --image gcr.io/PROJECT_ID/startup-assessment-app \
  --region us-central1 \
  --platform managed \
  --allow-unauthenticated \
  --port 8080 \
  --memory 2Gi \
  --cpu 2 \
  --max-instances 10
```

## 📈 **Monitoring and Analytics**

### **Google Cloud Console**

- **Vertex AI**: Monitor text generation usage
- **Natural Language API**: Track sentiment analysis calls
- **Speech APIs**: Monitor transcription and synthesis
- **Cloud Storage**: Track data storage usage
- **Cloud Run**: Monitor application performance

### **Cost Tracking**

- **Billing Dashboard**: Real-time cost monitoring
- **Budget Alerts**: Set spending limits
- **Usage Reports**: Detailed API usage breakdown

## 🔍 **API Endpoints**

### **Core Endpoints**

- `POST /webhook/voice` - Handle incoming calls
- `POST /webhook/gather` - Process user responses
- `POST /webhook/status` - Call status updates
- `GET /health` - Health check with AI services status

### **Analysis Endpoints**

- `GET /conversations` - List all conversations
- `GET /analyze/<call_sid>` - Get detailed AI analysis
- `GET /health` - System health with AI capabilities

## 📊 **Data Structure**

### **Enhanced Conversation Record**

```json
{
  "call_sid": "CA1234567890",
  "start_time": "2024-01-01T10:00:00Z",
  "end_time": "2024-01-01T10:15:00Z",
  "questions_and_answers": [
    {
      "question": "What is your startup idea?",
      "answer": "We're building an AI platform...",
      "confidence": "0.95",
      "timestamp": "2024-01-01T10:01:00Z",
      "ai_analysis": {
        "analysis": "Strong technical foundation...",
        "sentiment_score": 0.8,
        "sentiment_magnitude": 0.9,
        "entities": ["AI", "platform", "startup"]
      }
    }
  ],
  "ai_summary": "Comprehensive startup analysis...",
  "startup_analysis": {
    "overall_sentiment": 0.7,
    "sentiment_magnitude": 0.8,
    "ai_analysis": "Investment readiness score: 8/10...",
    "confidence_score": 0.75
  },
  "metadata": {
    "total_questions": 10,
    "average_confidence": 0.92,
    "ai_services_used": [
      "Vertex AI",
      "Natural Language API",
      "Text-to-Speech",
      "Speech-to-Text"
    ],
    "analysis_timestamp": "2024-01-01T10:15:00Z"
  }
}
```

## 🎯 **Key Advantages of Google Cloud AI Version**

### **1. Cost Efficiency**

- Uses your existing GCP credits
- No external API costs
- Integrated billing and monitoring
- Predictable pricing

### **2. Performance**

- Google's state-of-the-art AI models
- Low latency with Google's infrastructure
- High availability and reliability
- Global edge locations

### **3. Integration**

- Seamless Google Cloud ecosystem
- Unified monitoring and logging
- Easy scaling and deployment
- Enterprise-grade security

### **4. Advanced Features**

- Multi-language support
- Real-time sentiment analysis
- Entity extraction and classification
- Comprehensive startup evaluation

## 🚨 **Troubleshooting**

### **Common Issues**

1. **Authentication Errors**: Check service account permissions
2. **API Not Enabled**: Ensure all required APIs are enabled
3. **Quota Exceeded**: Check API quotas in Google Cloud Console
4. **Billing Issues**: Verify billing account is active

### **Debug Commands**

```bash
# Check Google Cloud authentication
gcloud auth list

# Test API access
gcloud ai models list --region=us-central1

# Check service account permissions
gcloud projects get-iam-policy PROJECT_ID

# View logs
gcloud logs read --service=startup-assessment-app
```

## 📚 **Next Steps**

1. **Run Setup**: `./setup_gcp.sh`
2. **Configure Twilio**: Set webhook URLs
3. **Test Locally**: `python app_gcp.py`
4. **Deploy**: `gcloud builds submit --config cloudbuild.yaml`
5. **Monitor**: Check Google Cloud Console

## 🎉 **Ready to Deploy!**

Your Google Cloud AI-powered startup assessment agent is ready to revolutionize how you evaluate startups using your 300 GCP credits!

**Estimated Usage**: 2,000-6,000 assessment calls with your credits
**Cost per Call**: ~$0.05-0.15
**AI Services**: Vertex AI, Natural Language API, Speech APIs
**Storage**: Google Cloud Storage with full transcription

Happy coding with Google Cloud AI! 🚀

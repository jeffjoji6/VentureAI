# 🚀 Quick Deployment Guide

## Prerequisites Checklist

- [ ] Google Cloud Platform account with billing enabled
- [ ] Twilio account with phone number
- [ ] Python 3.11+ installed
- [ ] Google Cloud CLI installed and authenticated

## Step-by-Step Deployment

### 1. Setup Google Cloud Project

```bash
# Set your project ID
export PROJECT_ID="your-project-id"
gcloud config set project $PROJECT_ID

# Enable required APIs
gcloud services enable aiplatform.googleapis.com
gcloud services enable language.googleapis.com
gcloud services enable texttospeech.googleapis.com
gcloud services enable speech.googleapis.com
gcloud services enable storage.googleapis.com
gcloud services enable run.googleapis.com
gcloud services enable cloudbuild.googleapis.com
```

### 2. Create Service Account

```bash
# Create service account
gcloud iam service-accounts create startup-assessment-sa \
    --display-name="Startup Assessment Service Account"

# Grant permissions
gcloud projects add-iam-policy-binding $PROJECT_ID \
    --member="serviceAccount:startup-assessment-sa@$PROJECT_ID.iam.gserviceaccount.com" \
    --role="roles/aiplatform.user"

gcloud projects add-iam-policy-binding $PROJECT_ID \
    --member="serviceAccount:startup-assessment-sa@$PROJECT_ID.iam.gserviceaccount.com" \
    --role="roles/storage.admin"

# Create and download key
gcloud iam service-accounts keys create gcp-credentials.json \
    --iam-account=startup-assessment-sa@$PROJECT_ID.iam.gserviceaccount.com
```

### 3. Configure Environment

Create `.env` file:

```bash
# Copy from example
cp env.example .env

# Edit with your values
nano .env
```

Required values:

```env
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_PHONE_NUMBER=your_twilio_phone_number
GOOGLE_CLOUD_PROJECT_ID=your_project_id
GOOGLE_CLOUD_LOCATION=us-central1
GOOGLE_APPLICATION_CREDENTIALS=gcp-credentials.json
GOOGLE_CLOUD_BUCKET_NAME=your_project_id_startup_assessments
```

### 4. Deploy to Cloud Run

```bash
# Deploy using Cloud Build
gcloud builds submit --config cloudbuild.yaml

# Make service public
gcloud run services add-iam-policy-binding startup-assessment-app \
    --member=allUsers \
    --role=roles/run.invoker \
    --region=us-central1
```

### 5. Test Deployment

```bash
# Get service URL
SERVICE_URL=$(gcloud run services describe startup-assessment-app \
    --region=us-central1 --format="value(status.url)")

# Test health endpoint
curl $SERVICE_URL/health

# Test conversations endpoint
curl $SERVICE_URL/conversations
```

### 6. Update Twilio Webhook

In your Twilio Console:

1. Go to Phone Numbers → Manage → Active Numbers
2. Click on your Twilio phone number
3. Set Voice webhook URL to: `https://your-service-url/webhook/voice`
4. Set HTTP method to POST
5. Save configuration

## Verification

### ✅ Health Check

```bash
curl https://your-service-url/health
```

Should return:

```json
{
  "status": "healthy",
  "cloud_service_available": true,
  "storage": "Google Cloud Storage"
}
```

### ✅ Test Call

```bash
# Install dependencies
pip install twilio python-dotenv

# Run test call script
python call_startup.py +1234567890
```

### ✅ Check Storage

```bash
# List conversations
curl https://your-service-url/conversations

# Should return empty array initially:
{"conversations": []}
```

## Troubleshooting

### Service Not Accessible

```bash
# Check service status
gcloud run services describe startup-assessment-app --region=us-central1

# Check IAM permissions
gcloud run services get-iam-policy startup-assessment-app --region=us-central1
```

### API Errors

```bash
# View logs
gcloud logs read --service=startup-assessment-app --limit=50

# Check specific errors
gcloud logs read --service=startup-assessment-app --filter="severity>=ERROR"
```

### Storage Issues

```bash
# Check bucket exists
gsutil ls gs://your-project-id-startup-assessments

# Check service account permissions
gcloud projects get-iam-policy your-project-id \
    --flatten="bindings[].members" \
    --filter="bindings.members:startup-assessment-sa@your-project-id.iam.gserviceaccount.com"
```

## Cost Optimization

### Free Tier Limits

- Google Cloud Run: 2 million requests/month
- Google Cloud Storage: 5GB/month
- Twilio: Pay per minute for calls

### Monitoring Costs

```bash
# Check current usage
gcloud billing budgets list --billing-account=YOUR_BILLING_ACCOUNT

# Set up billing alerts in Google Cloud Console
```

## Security Best Practices

1. **Never commit credentials**:

   ```bash
   echo "*.json" >> .gitignore
   echo ".env" >> .gitignore
   ```

2. **Use least privilege**:

   - Only grant necessary IAM roles
   - Regularly rotate service account keys

3. **Monitor access**:
   ```bash
   # Check recent access
   gcloud logging read "resource.type=cloud_run_revision" --limit=10
   ```

## Next Steps

1. **Customize Questions**: Edit `STARTUP_QUESTIONS` in `app_robust.py`
2. **Add Authentication**: Implement API key authentication for production
3. **Set Up Monitoring**: Configure alerts for errors and high usage
4. **Scale**: Adjust Cloud Run settings for expected traffic

---

**🎉 Your startup assessment system is now live and ready to conduct interviews!**

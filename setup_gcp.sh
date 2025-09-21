#!/bin/bash

# Startup Assessment AI Agent - Google Cloud AI Setup Script

echo "🚀 Setting up Startup Assessment AI Agent with Google Cloud AI..."

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed."
    exit 1
fi

# Check if gcloud is installed
if ! command -v gcloud &> /dev/null; then
    echo "❌ Google Cloud CLI is required but not installed."
    echo "Please install it from: https://cloud.google.com/sdk/docs/install"
    exit 1
fi

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing Google Cloud AI dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Create necessary directories
echo "📁 Creating directories..."
mkdir -p conversations
mkdir -p logs

# Check if .env file exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found. Creating from template..."
    cp env.example .env
    echo "📝 Please edit .env file with your actual API keys and credentials."
    echo "   Required: TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_PHONE_NUMBER"
    echo "   Required: GOOGLE_CLOUD_PROJECT_ID, GOOGLE_APPLICATION_CREDENTIALS"
fi

# Set up Google Cloud project
echo "☁️  Setting up Google Cloud project..."
read -p "Enter your Google Cloud Project ID: " PROJECT_ID

if [ -z "$PROJECT_ID" ]; then
    echo "❌ Project ID is required."
    exit 1
fi

# Set the project
gcloud config set project $PROJECT_ID

# Enable required APIs
echo "🔌 Enabling Google Cloud APIs..."
gcloud services enable aiplatform.googleapis.com
gcloud services enable language.googleapis.com
gcloud services enable texttospeech.googleapis.com
gcloud services enable speech.googleapis.com
gcloud services enable storage.googleapis.com
gcloud services enable run.googleapis.com
gcloud services enable cloudbuild.googleapis.com

# Create service account
echo "👤 Creating service account..."
gcloud iam service-accounts create startup-assessment-sa \
    --display-name="Startup Assessment AI Agent" \
    --description="Service account for startup assessment AI agent"

# Grant permissions
echo "🔐 Granting permissions..."
gcloud projects add-iam-policy-binding $PROJECT_ID \
    --member="serviceAccount:startup-assessment-sa@$PROJECT_ID.iam.gserviceaccount.com" \
    --role="roles/aiplatform.user"

gcloud projects add-iam-policy-binding $PROJECT_ID \
    --member="serviceAccount:startup-assessment-sa@$PROJECT_ID.iam.gserviceaccount.com" \
    --role="roles/storage.admin"

gcloud projects add-iam-policy-binding $PROJECT_ID \
    --member="serviceAccount:startup-assessment-sa@$PROJECT_ID.iam.gserviceaccount.com" \
    --role="roles/speech.admin"

gcloud projects add-iam-policy-binding $PROJECT_ID \
    --member="serviceAccount:startup-assessment-sa@$PROJECT_ID.iam.gserviceaccount.com" \
    --role="roles/language.admin"

gcloud projects add-iam-policy-binding $PROJECT_ID \
    --member="serviceAccount:startup-assessment-sa@$PROJECT_ID.iam.gserviceaccount.com" \
    --role="roles/cloudsql.client"

# Create and download key
echo "🔑 Creating service account key..."
gcloud iam service-accounts keys create service-account-key.json \
    --iam-account=startup-assessment-sa@$PROJECT_ID.iam.gserviceaccount.com

# Update .env file with project ID
echo "📝 Updating .env file..."
sed -i.bak "s/your_google_cloud_project_id/$PROJECT_ID/g" .env
sed -i.bak "s/your_project_id_startup_assessments/$PROJECT_ID-startup-assessments/g" .env
sed -i.bak "s/path_to_your_service_account_key.json/.\/service-account-key.json/g" .env

# Create storage bucket
echo "🪣 Creating storage bucket..."
gsutil mb gs://$PROJECT_ID-startup-assessments

# Test the setup
echo "🧪 Testing Google Cloud AI setup..."
python test_setup_gcp.py

echo ""
echo "✅ Google Cloud AI setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit .env file with your Twilio credentials"
echo "2. Run: source venv/bin/activate"
echo "3. For local testing: python app_gcp.py"
echo "4. For deployment: gcloud builds submit --config cloudbuild.yaml"
echo "5. See TESTING_GUIDE.md for detailed instructions"
echo ""
echo "Google Cloud AI services enabled:"
echo "  - Vertex AI (Text Generation)"
echo "  - Natural Language API (Sentiment Analysis)"
echo "  - Text-to-Speech API"
echo "  - Speech-to-Text API"
echo "  - Cloud Storage"
echo ""
echo "Happy coding with Google Cloud AI! 🎉"

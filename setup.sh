#!/bin/bash

# Startup Assessment AI Agent - Quick Setup Script

echo "🚀 Setting up Startup Assessment AI Agent..."

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed."
    exit 1
fi

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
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
    echo "   Required: GOOGLE_CLOUD_PROJECT_ID, OPENAI_API_KEY"
    echo "   Optional: GOOGLE_APPLICATION_CREDENTIALS (for Google Cloud features)"
fi

# Test the setup
echo "🧪 Testing setup..."
python test_setup.py

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit .env file with your API keys"
echo "2. Run: source venv/bin/activate"
echo "3. For local testing: python app_local.py"
echo "4. For full deployment: python app.py"
echo "5. See TESTING_GUIDE.md for detailed instructions"
echo ""
echo "Happy coding! 🎉"

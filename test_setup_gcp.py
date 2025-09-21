#!/usr/bin/env python3
"""
Test script to verify Google Cloud AI setup and configuration
"""

import os
import sys
from dotenv import load_dotenv

def test_environment_variables():
    """Test that all required environment variables are set"""
    print("Testing Google Cloud AI environment variables...")
    
    load_dotenv()
    
    required_vars = {
        'TWILIO_ACCOUNT_SID': 'Twilio Account SID',
        'TWILIO_AUTH_TOKEN': 'Twilio Auth Token',
        'TWILIO_PHONE_NUMBER': 'Twilio Phone Number',
        'GOOGLE_CLOUD_PROJECT_ID': 'Google Cloud Project ID',
        'GOOGLE_APPLICATION_CREDENTIALS': 'Google Cloud Service Account Key'
    }
    
    missing_vars = []
    for var, description in required_vars.items():
        value = os.getenv(var)
        if not value:
            missing_vars.append(f"  - {var}: {description}")
        else:
            print(f"  ✓ {var}: {'*' * min(len(value), 8)}...")
    
    if missing_vars:
        print("\n❌ Missing required environment variables:")
        for var in missing_vars:
            print(var)
        return False
    
    print("✓ All required environment variables are set")
    return True

def test_imports():
    """Test that all required Google Cloud AI packages can be imported"""
    print("\nTesting Google Cloud AI package imports...")
    
    packages = [
        ('flask', 'Flask'),
        ('twilio', 'Twilio'),
        ('google.cloud.storage', 'Google Cloud Storage'),
        ('google.cloud.speech', 'Google Cloud Speech'),
        ('google.cloud.aiplatform', 'Vertex AI'),
        ('google.cloud.language_v1', 'Natural Language API'),
        ('google.cloud.texttospeech', 'Text-to-Speech API'),
        ('dotenv', 'python-dotenv')
    ]
    
    failed_imports = []
    for package, name in packages:
        try:
            __import__(package)
            print(f"  ✓ {name}")
        except ImportError as e:
            print(f"  ❌ {name}: {e}")
            failed_imports.append(name)
    
    if failed_imports:
        print(f"\n❌ Failed to import: {', '.join(failed_imports)}")
        print("Run: pip install -r requirements.txt")
        return False
    
    print("✓ All Google Cloud AI packages imported successfully")
    return True

def test_google_cloud_services():
    """Test that Google Cloud services can be initialized"""
    print("\nTesting Google Cloud AI service initialization...")
    
    try:
        from services.google_ai_agent import GoogleAIAgent
        from services.google_cloud_service import GoogleCloudService
        from services.transcription_service import TranscriptionService
        
        # Test Google AI Agent
        try:
            ai_agent = GoogleAIAgent()
            print("  ✓ Google AI Agent initialized")
        except Exception as e:
            print(f"  ❌ Google AI Agent: {e}")
            return False
        
        # Test Google Cloud Service
        try:
            google_service = GoogleCloudService()
            print("  ✓ Google Cloud Service initialized")
        except Exception as e:
            print(f"  ❌ Google Cloud Service: {e}")
            return False
        
        # Test Transcription Service
        try:
            transcription_service = TranscriptionService()
            print("  ✓ Transcription Service initialized")
        except Exception as e:
            print(f"  ❌ Transcription Service: {e}")
            return False
        
        print("✓ All Google Cloud AI services initialized successfully")
        return True
        
    except Exception as e:
        print(f"❌ Google Cloud AI service initialization failed: {e}")
        return False

def test_flask_app():
    """Test that Flask app can be created"""
    print("\nTesting Flask app with Google Cloud AI...")
    
    try:
        from app_gcp import app
        print("  ✓ Flask app created")
        
        # Test configuration
        if app.config.get('SECRET_KEY'):
            print("  ✓ Secret key configured")
        else:
            print("  ⚠️  Secret key not configured")
        
        print("✓ Flask app test passed")
        return True
        
    except Exception as e:
        print(f"❌ Flask app test failed: {e}")
        return False

def test_ai_capabilities():
    """Test basic AI capabilities"""
    print("\nTesting Google Cloud AI capabilities...")
    
    try:
        from services.google_ai_agent import GoogleAIAgent
        
        ai_agent = GoogleAIAgent()
        
        # Test with sample data
        sample_qa = [
            {
                'question': 'What is your startup idea?',
                'answer': 'We are building an AI-powered platform for startup assessment.',
                'confidence': '0.95',
                'timestamp': '2024-01-01T10:00:00Z'
            }
        ]
        
        # Test summary generation
        try:
            summary = ai_agent.create_summary(sample_qa)
            if summary and len(summary) > 10:
                print("  ✓ AI Summary generation working")
            else:
                print("  ⚠️  AI Summary generation returned empty result")
        except Exception as e:
            print(f"  ❌ AI Summary generation failed: {e}")
            return False
        
        # Test response analysis
        try:
            analysis = ai_agent.analyze_response("What is your startup idea?", "We are building an AI platform.")
            if analysis and 'analysis' in analysis:
                print("  ✓ Response analysis working")
            else:
                print("  ⚠️  Response analysis returned unexpected result")
        except Exception as e:
            print(f"  ❌ Response analysis failed: {e}")
            return False
        
        print("✓ Google Cloud AI capabilities working")
        return True
        
    except Exception as e:
        print(f"❌ AI capabilities test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Startup Assessment AI Agent - Google Cloud AI Setup Test")
    print("=" * 60)
    
    tests = [
        test_environment_variables,
        test_imports,
        test_google_cloud_services,
        test_flask_app,
        test_ai_capabilities
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print("=" * 60)
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Your Google Cloud AI setup is ready.")
        print("\nNext steps:")
        print("1. Run: python app_gcp.py")
        print("2. Configure your Twilio webhook URL")
        print("3. Test with a phone call")
        print("4. Deploy: gcloud builds submit --config cloudbuild.yaml")
    else:
        print("❌ Some tests failed. Please fix the issues above.")
        print("\nCommon fixes:")
        print("- Ensure Google Cloud credentials are properly set")
        print("- Check that all required APIs are enabled")
        print("- Verify service account permissions")
        sys.exit(1)

if __name__ == "__main__":
    main()

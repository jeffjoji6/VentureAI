#!/usr/bin/env python3
"""
Test script to verify the setup and configuration
"""

import os
import sys
from dotenv import load_dotenv

def test_environment_variables():
    """Test that all required environment variables are set"""
    print("Testing environment variables...")
    
    load_dotenv()
    
    required_vars = {
        'TWILIO_ACCOUNT_SID': 'Twilio Account SID',
        'TWILIO_AUTH_TOKEN': 'Twilio Auth Token',
        'TWILIO_PHONE_NUMBER': 'Twilio Phone Number',
        'GOOGLE_CLOUD_PROJECT_ID': 'Google Cloud Project ID',
        'OPENAI_API_KEY': 'OpenAI API Key'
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
    """Test that all required packages can be imported"""
    print("\nTesting package imports...")
    
    packages = [
        ('flask', 'Flask'),
        ('twilio', 'Twilio'),
        ('google.cloud.storage', 'Google Cloud Storage'),
        ('google.cloud.speech', 'Google Cloud Speech'),
        ('openai', 'OpenAI'),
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
    
    print("✓ All packages imported successfully")
    return True

def test_services():
    """Test that services can be initialized"""
    print("\nTesting service initialization...")
    
    try:
        from services.ai_agent import AIAgent
        from services.google_cloud_service import GoogleCloudService
        from services.transcription_service import TranscriptionService
        
        # Test AI Agent
        try:
            ai_agent = AIAgent()
            print("  ✓ AI Agent initialized")
        except Exception as e:
            print(f"  ❌ AI Agent: {e}")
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
        
        print("✓ All services initialized successfully")
        return True
        
    except Exception as e:
        print(f"❌ Service initialization failed: {e}")
        return False

def test_flask_app():
    """Test that Flask app can be created"""
    print("\nTesting Flask app...")
    
    try:
        from app import app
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

def main():
    """Run all tests"""
    print("🚀 Startup Assessment AI Agent - Setup Test")
    print("=" * 50)
    
    tests = [
        test_environment_variables,
        test_imports,
        test_services,
        test_flask_app
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print("=" * 50)
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Your setup is ready.")
        print("\nNext steps:")
        print("1. Run: python app.py")
        print("2. Configure your Twilio webhook URL")
        print("3. Test with a phone call")
    else:
        print("❌ Some tests failed. Please fix the issues above.")
        sys.exit(1)

if __name__ == "__main__":
    main()

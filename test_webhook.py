#!/usr/bin/env python3
"""
Test script to simulate Twilio webhook calls
"""

import requests
import json
from datetime import datetime

def test_voice_webhook(base_url="http://localhost:5000"):
    """Test the voice webhook endpoint"""
    print("🎤 Testing voice webhook...")
    
    # Simulate Twilio voice webhook data
    data = {
        'CallSid': 'CA1234567890abcdef1234567890abcdef',
        'From': '+1234567890',
        'To': '+0987654321',
        'CallStatus': 'in-progress'
    }
    
    try:
        response = requests.post(f"{base_url}/webhook/voice", data=data)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            print("✅ Voice webhook test passed!")
        else:
            print("❌ Voice webhook test failed!")
            
    except Exception as e:
        print(f"❌ Error testing voice webhook: {e}")

def test_gather_webhook(base_url="http://localhost:5000"):
    """Test the gather webhook endpoint"""
    print("\n🎯 Testing gather webhook...")
    
    # Simulate Twilio gather webhook data
    data = {
        'CallSid': 'CA1234567890abcdef1234567890abcdef',
        'SpeechResult': 'Yes, I am ready to begin',
        'Confidence': '0.95'
    }
    
    try:
        response = requests.post(f"{base_url}/webhook/gather", data=data)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            print("✅ Gather webhook test passed!")
        else:
            print("❌ Gather webhook test failed!")
            
    except Exception as e:
        print(f"❌ Error testing gather webhook: {e}")

def test_status_webhook(base_url="http://localhost:5000"):
    """Test the status webhook endpoint"""
    print("\n📊 Testing status webhook...")
    
    # Simulate Twilio status webhook data
    data = {
        'CallSid': 'CA1234567890abcdef1234567890abcdef',
        'CallStatus': 'completed'
    }
    
    try:
        response = requests.post(f"{base_url}/webhook/status", data=data)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            print("✅ Status webhook test passed!")
        else:
            print("❌ Status webhook test failed!")
            
    except Exception as e:
        print(f"❌ Error testing status webhook: {e}")

def test_health_endpoint(base_url="http://localhost:5000"):
    """Test the health endpoint"""
    print("\n🏥 Testing health endpoint...")
    
    try:
        response = requests.get(f"{base_url}/health")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        
        if response.status_code == 200:
            print("✅ Health endpoint test passed!")
        else:
            print("❌ Health endpoint test failed!")
            
    except Exception as e:
        print(f"❌ Error testing health endpoint: {e}")

def test_conversations_endpoint(base_url="http://localhost:5000"):
    """Test the conversations endpoint"""
    print("\n💬 Testing conversations endpoint...")
    
    try:
        response = requests.get(f"{base_url}/conversations")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        
        if response.status_code == 200:
            print("✅ Conversations endpoint test passed!")
        else:
            print("❌ Conversations endpoint test failed!")
            
    except Exception as e:
        print(f"❌ Error testing conversations endpoint: {e}")

def main():
    """Run all tests"""
    print("🧪 Startup Assessment AI Agent - Webhook Tests")
    print("=" * 50)
    
    # Test local server
    base_url = "http://localhost:5000"
    
    # Check if server is running
    try:
        response = requests.get(f"{base_url}/health", timeout=5)
        if response.status_code != 200:
            print("❌ Server is not running. Please start the app first:")
            print("   python app_local.py")
            return
    except requests.exceptions.RequestException:
        print("❌ Server is not running. Please start the app first:")
        print("   python app_local.py")
        return
    
    # Run all tests
    test_health_endpoint(base_url)
    test_voice_webhook(base_url)
    test_gather_webhook(base_url)
    test_status_webhook(base_url)
    test_conversations_endpoint(base_url)
    
    print("\n" + "=" * 50)
    print("🎉 All tests completed!")
    print("\nTo test with actual phone calls:")
    print("1. Use ngrok to expose your local server")
    print("2. Update Twilio webhook URL")
    print("3. Call your Twilio phone number")

if __name__ == "__main__":
    main()

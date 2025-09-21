#!/usr/bin/env python3

import requests
import json

# Test the conversation flow step by step
BASE_URL = "https://startup-assessment-app-z62glfat7a-uc.a.run.app"
CALL_SID = "debug_test_123"

def test_conversation_flow():
    print("🔍 Debugging Conversation Flow")
    print("=" * 50)
    
    # Step 1: Initial voice call
    print("1. Testing initial voice call...")
    response = requests.post(f"{BASE_URL}/webhook/voice", data={
        "CallSid": CALL_SID,
        "From": "+1234567890",
        "To": "+0987654321"
    })
    print(f"   Response: {response.text[:200]}...")
    
    # Step 2: First gather (ready check)
    print("\n2. Testing first gather (ready check)...")
    response = requests.post(f"{BASE_URL}/webhook/gather", data={
        "CallSid": CALL_SID,
        "SpeechResult": "yes",
        "Confidence": "0.9"
    })
    print(f"   Response: {response.text[:200]}...")
    
    # Step 3: Answer to first question
    print("\n3. Testing answer to first question...")
    response = requests.post(f"{BASE_URL}/webhook/gather", data={
        "CallSid": CALL_SID,
        "SpeechResult": "My startup is a food delivery app that solves the problem of long wait times",
        "Confidence": "0.8"
    })
    print(f"   Response: {response.text[:200]}...")
    
    # Step 4: Check conversations
    print("\n4. Checking saved conversations...")
    response = requests.get(f"{BASE_URL}/conversations")
    print(f"   Response: {response.text}")

if __name__ == "__main__":
    test_conversation_flow()

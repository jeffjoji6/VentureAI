#!/usr/bin/env python3
"""
Simple script to initiate startup assessment calls using Twilio API
Usage: python call_startup.py +1234567890
"""

import sys
import os
from twilio.rest import Client
from dotenv import load_dotenv

def initiate_startup_call(to_number):
    """Initiate a startup assessment call"""
    
    # Load environment variables
    load_dotenv()
    
    # Get Twilio credentials
    account_sid = os.getenv('TWILIO_ACCOUNT_SID')
    auth_token = os.getenv('TWILIO_AUTH_TOKEN')
    twilio_number = os.getenv('TWILIO_PHONE_NUMBER')
    
    if not all([account_sid, auth_token, twilio_number]):
        print("❌ Missing Twilio credentials. Please check your .env file.")
        return None
    
    # Initialize Twilio client
    client = Client(account_sid, auth_token)
    
    # Your deployed webhook URL
    webhook_url = "https://startup-assessment-app-839200730659.us-central1.run.app/webhook/voice"
    
    try:
        print(f"📞 Initiating startup assessment call to {to_number}...")
        
        # Initiate the call
        call = client.calls.create(
            to=to_number,
            from_=twilio_number,
            url=webhook_url,
            method='POST'
        )
        
        print(f"✅ Call initiated successfully!")
        print(f"📞 Call SID: {call.sid}")
        print(f"📱 To: {to_number}")
        print(f"📱 From: {twilio_number}")
        print(f"🌐 Webhook: {webhook_url}")
        print(f"📊 Status: {call.status}")
        print(f"\n🎯 The AI agent will now conduct a startup assessment interview!")
        print(f"📋 The call will include 10 pre-defined startup questions")
        print(f"🤖 AI analysis will be performed using Google Cloud AI")
        print(f"💾 Results will be stored in Google Cloud Storage")
        
        return call.sid
        
    except Exception as e:
        print(f"❌ Error initiating call: {str(e)}")
        return None

def main():
    """Main function"""
    if len(sys.argv) != 2:
        print("Usage: python call_startup.py +1234567890")
        print("Example: python call_startup.py +15551234567")
        sys.exit(1)
    
    to_number = sys.argv[1]
    
    # Ensure phone number has country code
    if not to_number.startswith('+'):
        to_number = '+' + to_number
    
    print("🚀 Startup Assessment AI Agent - Call Initiator")
    print("=" * 50)
    
    # Initiate the call
    call_sid = initiate_startup_call(to_number)
    
    if call_sid:
        print(f"\n🎉 Call is now in progress! Check your phone for the incoming call.")
        print(f"📊 You can monitor the call status in the Twilio Console")
    else:
        print(f"\n❌ Failed to initiate call. Please check your credentials and try again.")
        sys.exit(1)

if __name__ == "__main__":
    main()

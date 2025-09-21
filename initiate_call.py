#!/usr/bin/env python3
"""
Script to initiate startup assessment calls using Twilio API
"""

import os
from twilio.rest import Client
from dotenv import load_dotenv

def initiate_startup_assessment_call(to_number, from_number=None):
    """
    Initiate a startup assessment call
    
    Args:
        to_number (str): Phone number to call (e.g., "+1234567890")
        from_number (str): Your Twilio phone number (optional, uses env var if not provided)
    """
    # Load environment variables
    load_dotenv()
    
    # Get Twilio credentials
    account_sid = os.getenv('TWILIO_ACCOUNT_SID')
    auth_token = os.getenv('TWILIO_AUTH_TOKEN')
    twilio_number = from_number or os.getenv('TWILIO_PHONE_NUMBER')
    
    if not all([account_sid, auth_token, twilio_number]):
        print("❌ Missing Twilio credentials. Please check your .env file.")
        return None
    
    # Initialize Twilio client
    client = Client(account_sid, auth_token)
    
    # Your deployed webhook URL
    webhook_url = "https://startup-assessment-app-839200730659.us-central1.run.app/webhook/voice"
    
    try:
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
        
        return call.sid
        
    except Exception as e:
        print(f"❌ Error initiating call: {str(e)}")
        return None

def check_call_status(call_sid):
    """
    Check the status of a call
    
    Args:
        call_sid (str): The call SID to check
    """
    load_dotenv()
    
    account_sid = os.getenv('TWILIO_ACCOUNT_SID')
    auth_token = os.getenv('TWILIO_AUTH_TOKEN')
    
    if not all([account_sid, auth_token]):
        print("❌ Missing Twilio credentials.")
        return
    
    client = Client(account_sid, auth_token)
    
    try:
        call = client.calls(call_sid).fetch()
        print(f"📊 Call Status: {call.status}")
        print(f"⏱️  Duration: {call.duration} seconds")
        print(f"💰 Price: ${call.price}")
        return call.status
    except Exception as e:
        print(f"❌ Error checking call status: {str(e)}")
        return None

def main():
    """Main function to demonstrate call initiation"""
    print("🚀 Startup Assessment AI Agent - Call Initiator")
    print("=" * 50)
    
    # Example usage
    to_number = input("Enter phone number to call (e.g., +1234567890): ").strip()
    
    if not to_number:
        print("❌ No phone number provided.")
        return
    
    # Ensure phone number has country code
    if not to_number.startswith('+'):
        to_number = '+' + to_number
    
    print(f"\n📞 Initiating startup assessment call to {to_number}...")
    
    # Initiate the call
    call_sid = initiate_startup_assessment_call(to_number)
    
    if call_sid:
        print(f"\n🎯 The AI agent will now conduct a startup assessment interview!")
        print(f"📋 The call will include 10 pre-defined startup questions")
        print(f"🤖 AI analysis will be performed using Google Cloud AI")
        print(f"💾 Results will be stored in Google Cloud Storage")
        
        # Optionally check call status
        check_now = input("\nCheck call status now? (y/n): ").strip().lower()
        if check_now == 'y':
            check_call_status(call_sid)

if __name__ == "__main__":
    main()

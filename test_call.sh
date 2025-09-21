#!/bin/bash

# Test script to initiate a startup assessment call using Twilio API

echo "🚀 Startup Assessment AI Agent - Call Test"
echo "=========================================="

# Check if .env file exists
if [ ! -f .env ]; then
    echo "❌ .env file not found. Please create it with your Twilio credentials."
    echo "Required variables:"
    echo "  TWILIO_ACCOUNT_SID=your_account_sid"
    echo "  TWILIO_AUTH_TOKEN=your_auth_token"
    echo "  TWILIO_PHONE_NUMBER=your_phone_number"
    exit 1
fi

# Load environment variables
source .env

# Check if required variables are set
if [ -z "$TWILIO_ACCOUNT_SID" ] || [ -z "$TWILIO_AUTH_TOKEN" ] || [ -z "$TWILIO_PHONE_NUMBER" ]; then
    echo "❌ Missing required Twilio credentials in .env file"
    exit 1
fi

# Get phone number to call
read -p "Enter phone number to call (e.g., +1234567890): " TO_NUMBER

if [ -z "$TO_NUMBER" ]; then
    echo "❌ No phone number provided"
    exit 1
fi

# Ensure phone number has country code
if [[ ! $TO_NUMBER == +* ]]; then
    TO_NUMBER="+$TO_NUMBER"
fi

echo "📞 Initiating call to $TO_NUMBER..."

# Make the API call to Twilio
RESPONSE=$(curl -s -X POST "https://api.twilio.com/2010-04-01/Accounts/$TWILIO_ACCOUNT_SID/Calls.json" \
    --data-urlencode "To=$TO_NUMBER" \
    --data-urlencode "From=$TWILIO_PHONE_NUMBER" \
    --data-urlencode "Url=https://startup-assessment-app-839200730659.us-central1.run.app/webhook/voice" \
    --data-urlencode "Method=POST" \
    -u "$TWILIO_ACCOUNT_SID:$TWILIO_AUTH_TOKEN")

# Check if the call was successful
if echo "$RESPONSE" | grep -q '"sid"'; then
    CALL_SID=$(echo "$RESPONSE" | grep -o '"sid":"[^"]*"' | cut -d'"' -f4)
    echo "✅ Call initiated successfully!"
    echo "📞 Call SID: $CALL_SID"
    echo "📱 To: $TO_NUMBER"
    echo "📱 From: $TWILIO_PHONE_NUMBER"
    echo "🤖 The AI agent will now conduct the startup assessment interview!"
else
    echo "❌ Failed to initiate call"
    echo "Response: $RESPONSE"
fi

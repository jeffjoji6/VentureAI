#!/usr/bin/env python3
"""
Script to view call transcripts from the Startup Assessment App
"""

import requests
import json
import os
from datetime import datetime

def get_conversations():
    """Get list of conversations from the API"""
    try:
        response = requests.get("https://startup-assessment-app-839200730659.us-central1.run.app/conversations")
        if response.status_code == 200:
            return response.json()['conversations']
        else:
            print(f"Error: {response.status_code} - {response.text}")
            return []
    except Exception as e:
        print(f"Error fetching conversations: {e}")
        return []

def get_conversation_details(filename):
    """Get detailed conversation data"""
    try:
        response = requests.get(f"https://startup-assessment-app-839200730659.us-central1.run.app/conversations/{filename}")
        if response.status_code == 200:
            return response.json()
        else:
            print(f"Error: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print(f"Error fetching conversation details: {e}")
        return None

def main():
    print("🎯 Startup Assessment Call Transcripts")
    print("=" * 50)
    
    # Get list of conversations
    conversations = get_conversations()
    
    if not conversations:
        print("No conversations found.")
        return
    
    print(f"Found {len(conversations)} conversation(s):")
    print()
    
    for i, conv in enumerate(conversations, 1):
        filename = conv['filename']
        print(f"{i}. {filename}")
        
        # Extract call info from filename
        if '_' in filename:
            parts = filename.split('_')
            call_sid = parts[0]
            date_part = parts[1]
            time_part = parts[2].replace('.json', '')
            print(f"   Call SID: {call_sid}")
            print(f"   Date: {date_part}")
            print(f"   Time: {time_part}")
        
        # Try to get conversation details
        print("   Fetching conversation details...")
        details = get_conversation_details(filename)
        if details:
            print(f"   ✅ Found conversation with {len(details.get('questions_and_answers', []))} Q&A pairs")
            print(f"   📅 Started: {details.get('start_time', 'Unknown')}")
            print(f"   📅 Ended: {details.get('end_time', 'Unknown')}")
        else:
            print("   ❌ Could not fetch conversation details")
        
        print()
    
    # For now, let's show how to access the data
    print("📋 How to Access Full Transcripts:")
    print("1. The conversations are stored as JSON files on the Cloud Run server")
    print("2. Each file contains:")
    print("   - Call SID and timestamps")
    print("   - All questions and answers")
    print("   - Speech recognition confidence scores")
    print("   - Assessment summary")
    print()
    print("3. To view a specific transcript, you can:")
    print("   - Check Cloud Run logs for the conversation data")
    print("   - Access the JSON file directly on the server")
    print("   - Use the /conversations endpoint to get the file list")
    print()
    print("💡 Tip: The conversation data includes:")
    print("   - Question: The exact question asked")
    print("   - Answer: The user's speech-to-text response")
    print("   - Confidence: Speech recognition confidence (0.0-1.0)")
    print("   - Timestamp: When the response was given")

if __name__ == "__main__":
    main()

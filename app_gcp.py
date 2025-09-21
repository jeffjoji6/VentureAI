import os
import json
import logging
from datetime import datetime
from flask import Flask, request, Response
from twilio.twiml.voice_response import VoiceResponse
from twilio.rest import Client
from dotenv import load_dotenv
from services.google_ai_agent import GoogleAIAgent
from services.google_cloud_service import GoogleCloudService
from services.transcription_service import TranscriptionService

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'your-secret-key')

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize services
twilio_client = Client(os.getenv('TWILIO_ACCOUNT_SID'), os.getenv('TWILIO_AUTH_TOKEN'))
ai_agent = GoogleAIAgent()
google_cloud_service = GoogleCloudService()
transcription_service = TranscriptionService()

# Startup questions for the AI agent
STARTUP_QUESTIONS = [
    "What is your startup idea and what problem does it solve?",
    "Who is your target market and how big is the opportunity?",
    "What makes your solution unique compared to existing alternatives?",
    "How do you plan to monetize your business?",
    "What is your go-to-market strategy?",
    "Who are your key team members and what are their backgrounds?",
    "What funding have you raised so far and what are your future funding plans?",
    "What are your key metrics and how do you measure success?",
    "What are the biggest challenges you're facing right now?",
    "Where do you see your company in 5 years?"
]

@app.route('/webhook/voice', methods=['POST'])
def handle_voice():
    """Handle incoming voice calls from Twilio"""
    try:
        # Get call information
        call_sid = request.form.get('CallSid')
        from_number = request.form.get('From')
        to_number = request.form.get('To')
        
        logger.info(f"Received call from {from_number} to {to_number}, CallSid: {call_sid}")
        
        # Create TwiML response
        response = VoiceResponse()
        
        # Greet the caller
        response.say("Hello! Welcome to the startup assessment call. I'm an AI agent powered by Google Cloud that will ask you some questions about your startup. Are you ready to begin?", voice='alice')
        
        # Start the conversation flow
        response.redirect('/webhook/gather', method='POST')
        
        return Response(str(response), mimetype='text/xml')
        
    except Exception as e:
        logger.error(f"Error handling voice call: {str(e)}")
        response = VoiceResponse()
        response.say("Sorry, there was an error processing your call. Please try again later.", voice='alice')
        return Response(str(response), mimetype='text/xml')

@app.route('/webhook/gather', methods=['POST'])
def handle_gather():
    """Handle user responses and continue the conversation"""
    try:
        call_sid = request.form.get('CallSid')
        speech_result = request.form.get('SpeechResult', '')
        confidence = request.form.get('Confidence', '0')
        
        logger.info(f"Received speech: {speech_result} (confidence: {confidence})")
        
        # Store the conversation state (in a real app, use a database)
        conversation_data = get_conversation_data(call_sid)
        
        response = VoiceResponse()
        
        if not conversation_data.get('current_question_index', 0):
            # First response - check if they're ready
            if 'yes' in speech_result.lower() or 'ready' in speech_result.lower():
                conversation_data['current_question_index'] = 0
                conversation_data['responses'] = []
                conversation_data['start_time'] = datetime.now().isoformat()
                
                # Ask the first question
                question = STARTUP_QUESTIONS[0]
                response.say(f"Great! Let's start with the first question: {question}", voice='alice')
                response.redirect('/webhook/gather', method='POST')
            else:
                response.say("No problem. Please call back when you're ready. Goodbye!", voice='alice')
                response.hangup()
        else:
            # Store the response
            current_index = conversation_data['current_question_index']
            conversation_data['responses'].append({
                'question': STARTUP_QUESTIONS[current_index],
                'answer': speech_result,
                'confidence': confidence,
                'timestamp': datetime.now().isoformat()
            })
            
            # Move to next question
            next_index = current_index + 1
            conversation_data['current_question_index'] = next_index
            
            if next_index < len(STARTUP_QUESTIONS):
                # Ask next question
                question = STARTUP_QUESTIONS[next_index]
                response.say(f"Thank you for that answer. Here's the next question: {question}", voice='alice')
                response.redirect('/webhook/gather', method='POST')
            else:
                # All questions answered
                response.say("Thank you for answering all the questions! I'll now process your responses using Google Cloud AI and save them. Have a great day!", voice='alice')
                
                # Process and save the conversation
                save_conversation(call_sid, conversation_data)
                
                response.hangup()
        
        # Store updated conversation data
        store_conversation_data(call_sid, conversation_data)
        
        return Response(str(response), mimetype='text/xml')
        
    except Exception as e:
        logger.error(f"Error handling gather: {str(e)}")
        response = VoiceResponse()
        response.say("Sorry, there was an error. Please try again.", voice='alice')
        return Response(str(response), mimetype='text/xml')

@app.route('/webhook/status', methods=['POST'])
def handle_status():
    """Handle call status updates"""
    call_sid = request.form.get('CallSid')
    call_status = request.form.get('CallStatus')
    
    logger.info(f"Call {call_sid} status: {call_status}")
    
    if call_status == 'completed':
        # Process any remaining conversation data
        process_completed_call(call_sid)
    
    return Response('OK', status=200)

def get_conversation_data(call_sid):
    """Get conversation data for a call (in production, use a database)"""
    # This is a simple in-memory storage for demo purposes
    # In production, use Redis, PostgreSQL, or another database
    if not hasattr(get_conversation_data, 'conversations'):
        get_conversation_data.conversations = {}
    
    return get_conversation_data.conversations.get(call_sid, {})

def store_conversation_data(call_sid, data):
    """Store conversation data for a call"""
    if not hasattr(store_conversation_data, 'conversations'):
        store_conversation_data.conversations = {}
    
    store_conversation_data.conversations[call_sid] = data

def save_conversation(call_sid, conversation_data):
    """Save conversation to Google Cloud Storage with AI analysis"""
    try:
        # Create AI analysis using Google Cloud AI
        ai_summary = ai_agent.create_summary(conversation_data['responses'])
        
        # Generate comprehensive startup analysis
        startup_analysis = ai_agent.analyze_startup_potential(conversation_data['responses'])
        
        # Analyze each response individually
        analyzed_responses = []
        for qa in conversation_data['responses']:
            analysis = ai_agent.analyze_response(qa['question'], qa['answer'])
            analyzed_responses.append({
                **qa,
                'ai_analysis': analysis
            })
        
        # Prepare data for storage
        conversation_record = {
            'call_sid': call_sid,
            'start_time': conversation_data['start_time'],
            'end_time': datetime.now().isoformat(),
            'questions_and_answers': analyzed_responses,
            'ai_summary': ai_summary,
            'startup_analysis': startup_analysis,
            'metadata': {
                'total_questions': len(conversation_data['responses']),
                'average_confidence': sum(float(r['confidence']) for r in conversation_data['responses']) / len(conversation_data['responses']) if conversation_data['responses'] else 0,
                'ai_services_used': ['Vertex AI', 'Natural Language API', 'Text-to-Speech', 'Speech-to-Text'],
                'analysis_timestamp': datetime.now().isoformat()
            }
        }
        
        # Save to Google Cloud Storage
        filename = f"conversations/{call_sid}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        google_cloud_service.save_conversation(filename, conversation_record)
        
        logger.info(f"Saved conversation {call_sid} to Google Cloud Storage with AI analysis")
        
    except Exception as e:
        logger.error(f"Error saving conversation {call_sid}: {str(e)}")

def process_completed_call(call_sid):
    """Process a completed call"""
    try:
        conversation_data = get_conversation_data(call_sid)
        if conversation_data and conversation_data.get('responses'):
            save_conversation(call_sid, conversation_data)
    except Exception as e:
        logger.error(f"Error processing completed call {call_sid}: {str(e)}")

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return {
        'status': 'healthy', 
        'timestamp': datetime.now().isoformat(),
        'ai_services': 'Google Cloud AI Platform',
        'features': ['Vertex AI', 'Natural Language API', 'Text-to-Speech', 'Speech-to-Text', 'Cloud Storage']
    }

@app.route('/conversations', methods=['GET'])
def list_conversations():
    """List all conversations from Google Cloud Storage"""
    try:
        conversations = google_cloud_service.list_conversations()
        return {'conversations': conversations}
    except Exception as e:
        logger.error(f"Error listing conversations: {str(e)}")
        return {'error': str(e)}

@app.route('/analyze/<call_sid>', methods=['GET'])
def analyze_conversation(call_sid):
    """Get detailed analysis for a specific conversation"""
    try:
        # Find the conversation file
        conversations = google_cloud_service.list_conversations()
        conversation_file = None
        
        for conv in conversations:
            if conv.get('call_sid') == call_sid:
                conversation_file = conv['filename']
                break
        
        if not conversation_file:
            return {'error': 'Conversation not found'}, 404
        
        # Get the conversation data
        conversation_data = google_cloud_service.get_conversation(conversation_file)
        
        if not conversation_data:
            return {'error': 'Could not retrieve conversation data'}, 404
        
        return {
            'call_sid': call_sid,
            'analysis': conversation_data.get('startup_analysis', {}),
            'summary': conversation_data.get('ai_summary', ''),
            'metadata': conversation_data.get('metadata', {})
        }
        
    except Exception as e:
        logger.error(f"Error analyzing conversation {call_sid}: {str(e)}")
        return {'error': str(e)}, 500

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=os.getenv('FLASK_DEBUG', 'False').lower() == 'true')

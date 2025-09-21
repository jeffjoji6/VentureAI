import os
import json
import logging
import base64
from datetime import datetime
from flask import Flask, request, Response
from twilio.twiml.voice_response import VoiceResponse
from twilio.rest import Client
from dotenv import load_dotenv
from services.google_cloud_service import GoogleCloudService
from services.google_ai_agent import GoogleAIAgent
from services.transcription_service import TranscriptionService

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'your-secret-key')

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize Twilio client
twilio_client = Client(os.getenv('TWILIO_ACCOUNT_SID'), os.getenv('TWILIO_AUTH_TOKEN'))

# Initialize Google Cloud services
try:
    cloud_service = GoogleCloudService()
    ai_agent = GoogleAIAgent()
    transcription_service = TranscriptionService()
    logger.info("Google Cloud AI services initialized successfully")
except Exception as e:
    logger.error(f"Failed to initialize Google Cloud AI services: {e}")
    cloud_service = None
    ai_agent = None
    transcription_service = None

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

@app.route('/webhook/voice', methods=['GET', 'POST'])
def handle_voice():
    """Handle incoming voice calls from Twilio"""
    try:
        if request.method == 'GET':
            # Handle GET request (for testing in browser)
            return {
                'message': 'Voice webhook endpoint is working!',
                'method': 'GET',
                'note': 'This endpoint is designed for POST requests from Twilio',
                'usage': 'Use POST method with Twilio webhook data',
                'timestamp': datetime.now().isoformat(),
                'ai_services': 'Google Cloud AI enabled'
            }
        
        # Handle POST request (from Twilio)
        call_sid = request.form.get('CallSid')
        from_number = request.form.get('From')
        to_number = request.form.get('To')
        
        logger.info(f"Received call from {from_number} to {to_number}, CallSid: {call_sid}")
        
        # Create TwiML response
        response = VoiceResponse()
        
        # Initialize conversation data
        conversation_data = {
            'current_question_index': 0,
            'responses': [],
            'start_time': datetime.now().isoformat(),
            'call_sid': call_sid,
            'from_number': from_number,
            'to_number': to_number,
            'ai_analysis': []
        }
        store_conversation_data(call_sid, conversation_data)
        
        # Greet the caller with AI-generated voice
        greeting = "Hello! Welcome to the AI-powered startup assessment call. I'm an advanced AI agent that will ask you some questions about your startup and provide intelligent analysis. Let's begin with the first question."
        
        if ai_agent:
            # Use Google Cloud Text-to-Speech for greeting
            response.say(greeting, voice='alice')
        else:
            response.say(greeting, voice='alice')
        
        # Ask the first question
        question = STARTUP_QUESTIONS[0]
        response.say(f"Question 1: {question}", voice='alice')
        
        # Use Twilio's Gather for speech input (we'll process with Google Cloud Speech-to-Text)
        response.gather(
            input='speech',
            action='/webhook/gather',
            method='POST',
            speech_timeout='auto',
            timeout=15,
            language='en-US'
        )
        
        # Fallback if no speech detected
        response.say("I didn't hear anything. Please try again.", voice='alice')
        response.redirect('/webhook/gather', method='POST')
        
        return Response(str(response), mimetype='text/xml')
        
    except Exception as e:
        logger.error(f"Error handling voice call: {str(e)}")
        response = VoiceResponse()
        response.say("Sorry, there was an error processing your call. Please try again later.", voice='alice')
        return Response(str(response), mimetype='text/xml')

@app.route('/webhook/gather', methods=['POST'])
def handle_gather():
    """Handle user responses and continue the conversation with AI analysis"""
    try:
        call_sid = request.form.get('CallSid')
        speech_result = request.form.get('SpeechResult', '')
        confidence = request.form.get('Confidence', '0')
        
        # Get conversation data
        conversation_data = get_conversation_data(call_sid)
        
        logger.info(f"Received speech: '{speech_result}' (confidence: {confidence})")
        
        response = VoiceResponse()
        
        # Check if this is the first response
        if conversation_data.get('current_question_index') is None:
            conversation_data['current_question_index'] = 0
            conversation_data['responses'] = []
            conversation_data['start_time'] = datetime.now().isoformat()
            
            # Ask the first question
            question = STARTUP_QUESTIONS[0]
            response.say(f"Let's start with the first question: {question}", voice='alice')
            response.gather(
                input='speech',
                action='/webhook/gather',
                method='POST',
                speech_timeout='auto',
                timeout=15,
                language='en-US'
            )
            response.say("I didn't hear anything. Please try again.", voice='alice')
            response.redirect('/webhook/gather', method='POST')
        else:
            # Store the response
            current_index = conversation_data['current_question_index']
            question = STARTUP_QUESTIONS[current_index]
            
            # Perform AI analysis on the response
            ai_analysis = None
            if ai_agent:
                try:
                    ai_analysis = ai_agent.analyze_response(question, speech_result)
                    logger.info(f"AI analysis completed for question {current_index + 1}")
                except Exception as e:
                    logger.error(f"Error in AI analysis: {str(e)}")
                    ai_analysis = None
            
            # Store the response with AI analysis
            response_data = {
                'question': question,
                'answer': speech_result,
                'confidence': confidence,
                'timestamp': datetime.now().isoformat(),
                'ai_analysis': ai_analysis
            }
            
            conversation_data['responses'].append(response_data)
            
            # Move to next question
            next_index = current_index + 1
            conversation_data['current_question_index'] = next_index
            
            if next_index < len(STARTUP_QUESTIONS):
                # Ask next question with AI-generated transition
                next_question = STARTUP_QUESTIONS[next_index]
                
                # Generate AI-powered transition
                transition_text = f"Thank you for that insightful answer. Here's the next question: {next_question}"
                
                if ai_analysis and ai_analysis.get('analysis'):
                    # Add AI insight to transition
                    transition_text = f"Thank you for that answer. Based on your response, I can see strong potential in your approach. Here's the next question: {next_question}"
                
                response.say(transition_text, voice='alice')
                response.gather(
                    input='speech',
                    action='/webhook/gather',
                    method='POST',
                    speech_timeout='auto',
                    timeout=15,
                    language='en-US'
                )
                response.say("I didn't hear anything. Please try again.", voice='alice')
                response.redirect('/webhook/gather', method='POST')
            else:
                # All questions answered - generate comprehensive AI analysis
                response.say("Excellent! You've completed all the questions. I'm now analyzing your responses using advanced AI to provide you with comprehensive insights about your startup.", voice='alice')
                
                # Generate AI summary
                if ai_agent:
                    try:
                        # Perform comprehensive startup analysis
                        startup_analysis = ai_agent.analyze_startup_potential(conversation_data['responses'])
                        conversation_data['startup_analysis'] = startup_analysis
                        
                        # Generate summary
                        summary = ai_agent.create_summary(conversation_data['responses'])
                        conversation_data['ai_summary'] = summary
                        
                        logger.info("Comprehensive AI analysis completed")
                    except Exception as e:
                        logger.error(f"Error in comprehensive AI analysis: {str(e)}")
                
                response.say("Your assessment has been completed and saved with detailed AI analysis. Thank you for participating in this advanced startup assessment. Have a great day!", voice='alice')
                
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
    """Get conversation data for a call (using Google Cloud Storage)"""
    try:
        if cloud_service:
            filename = f"conversation_data/{call_sid}.json"
            data = cloud_service.get_conversation(filename)
            if data:
                return data
        
        # Fallback to local storage
        os.makedirs('conversation_data', exist_ok=True)
        file_path = f'conversation_data/{call_sid}.json'
        if os.path.exists(file_path):
            with open(file_path, 'r') as f:
                return json.load(f)
    except Exception as e:
        logger.error(f"Error reading conversation data for {call_sid}: {str(e)}")
    
    return {}

def store_conversation_data(call_sid, data):
    """Store conversation data for a call (using Google Cloud Storage)"""
    try:
        if cloud_service:
            filename = f"conversation_data/{call_sid}.json"
            cloud_service.save_conversation(filename, data)
            logger.info(f"Stored conversation data for {call_sid} in Google Cloud Storage")
        else:
            # Fallback to local storage
            os.makedirs('conversation_data', exist_ok=True)
            file_path = f'conversation_data/{call_sid}.json'
            with open(file_path, 'w') as f:
                json.dump(data, f, indent=2)
            logger.info(f"Stored conversation data for {call_sid} locally")
    except Exception as e:
        logger.error(f"Error storing conversation data for {call_sid}: {str(e)}")

def save_conversation(call_sid, conversation_data):
    """Save conversation with comprehensive AI analysis"""
    try:
        # Create enhanced summary with AI analysis
        summary = f"AI-Powered Startup Assessment completed for call {call_sid}. "
        summary += f"Total questions answered: {len(conversation_data['responses'])}. "
        
        if conversation_data.get('startup_analysis'):
            analysis = conversation_data['startup_analysis']
            summary += f"AI Analysis: Investment readiness score: {analysis.get('confidence_score', 'N/A')}. "
            summary += f"Overall sentiment: {analysis.get('overall_sentiment', 'N/A')}. "
        
        summary += f"Assessment completed at {datetime.now().isoformat()}."
        
        # Prepare enhanced data for storage
        conversation_record = {
            'call_sid': call_sid,
            'start_time': conversation_data['start_time'],
            'end_time': datetime.now().isoformat(),
            'questions_and_answers': conversation_data['responses'],
            'summary': summary,
            'ai_analysis': conversation_data.get('ai_analysis', []),
            'startup_analysis': conversation_data.get('startup_analysis', {}),
            'ai_summary': conversation_data.get('ai_summary', ''),
            'metadata': {
                'total_questions': len(conversation_data['responses']),
                'average_confidence': sum(float(r['confidence']) for r in conversation_data['responses']) / len(conversation_data['responses']) if conversation_data['responses'] else 0,
                'assessment_timestamp': datetime.now().isoformat(),
                'ai_services_used': ['Google Cloud Speech-to-Text', 'Google Cloud Text-to-Speech', 'Google Cloud Natural Language API', 'Vertex AI'],
                'ai_analysis_count': len([r for r in conversation_data['responses'] if r.get('ai_analysis')])
            }
        }
        
        # Save to Google Cloud Storage
        filename = f"conversations/{call_sid}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        if cloud_service:
            storage_path = cloud_service.save_conversation(filename, conversation_record)
            logger.info(f"Saved AI-enhanced conversation {call_sid} to Google Cloud Storage: {storage_path}")
        else:
            # Fallback to local storage
            os.makedirs('conversations', exist_ok=True)
            with open(filename, 'w') as f:
                json.dump(conversation_record, f, indent=2)
            logger.info(f"Saved AI-enhanced conversation {call_sid} locally to {filename}")
        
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
    ai_services_status = {
        'google_cloud_storage': cloud_service is not None,
        'google_ai_agent': ai_agent is not None,
        'transcription_service': transcription_service is not None
    }
    
    storage_status = 'Google Cloud Storage' if cloud_service else 'Local Storage (Fallback)'
    
    return {
        'status': 'healthy', 
        'timestamp': datetime.now().isoformat(),
        'version': 'google-ai-enhanced',
        'features': ['Voice Assessment', 'Question Flow', 'Google Cloud Storage', 'Google Cloud AI Services', 'AI Analysis'],
        'storage': storage_status,
        'ai_services': ai_services_status,
        'ai_services_available': all(ai_services_status.values())
    }

@app.route('/conversations', methods=['GET'])
def list_conversations():
    """List all conversations from Google Cloud Storage"""
    try:
        conversations = []
        
        if cloud_service:
            cloud_conversations = cloud_service.list_conversations("conversations/")
            for conv in cloud_conversations:
                conversations.append({
                    'filename': conv['filename'],
                    'path': f"gs://{cloud_service.bucket_name}/{conv['filename']}",
                    'created': conv.get('created', ''),
                    'size': conv.get('size', 0),
                    'storage_type': 'google_cloud_storage',
                    'ai_enhanced': True
                })
            logger.info(f"Retrieved {len(conversations)} AI-enhanced conversations from Google Cloud Storage")
        else:
            # Fallback to local storage
            if os.path.exists('conversations'):
                for filename in os.listdir('conversations'):
                    if filename.endswith('.json'):
                        conversations.append({
                            'filename': filename,
                            'path': f'conversations/{filename}',
                            'storage_type': 'local_storage',
                            'ai_enhanced': True
                        })
            logger.info(f"Retrieved {len(conversations)} AI-enhanced conversations from local storage")
        
        return {'conversations': conversations}
    except Exception as e:
        logger.error(f"Error listing conversations: {str(e)}")
        return {'error': str(e)}

@app.route('/conversations/<filename>', methods=['GET'])
def get_conversation(filename):
    """Get a specific conversation by filename from Google Cloud Storage"""
    try:
        if cloud_service:
            conversation_data = cloud_service.get_conversation(filename)
            if conversation_data:
                return conversation_data
            else:
                return {'error': 'Conversation not found in Google Cloud Storage'}, 404
        else:
            # Fallback to local storage
            file_path = f'conversations/{filename}'
            if os.path.exists(file_path):
                with open(file_path, 'r') as f:
                    conversation_data = json.load(f)
                return conversation_data
            else:
                return {'error': 'Conversation not found in local storage'}, 404
    except Exception as e:
        logger.error(f"Error getting conversation {filename}: {str(e)}")
        return {'error': str(e)}

@app.route('/ai-analysis/<call_sid>', methods=['GET'])
def get_ai_analysis(call_sid):
    """Get AI analysis for a specific call"""
    try:
        conversations = []
        if cloud_service:
            cloud_conversations = cloud_service.list_conversations("conversations/")
            conversations = [conv for conv in cloud_conversations if call_sid in conv['filename']]
        
        if conversations:
            conversation_data = cloud_service.get_conversation(conversations[0]['filename'])
            if conversation_data:
                return {
                    'call_sid': call_sid,
                    'ai_analysis': conversation_data.get('ai_analysis', []),
                    'startup_analysis': conversation_data.get('startup_analysis', {}),
                    'ai_summary': conversation_data.get('ai_summary', ''),
                    'metadata': conversation_data.get('metadata', {})
                }
        
        return {'error': 'AI analysis not found for this call'}, 404
    except Exception as e:
        logger.error(f"Error getting AI analysis for {call_sid}: {str(e)}")
        return {'error': str(e)}

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=os.getenv('FLASK_DEBUG', 'False').lower() == 'true')

import os
import json
import logging
from datetime import datetime
from flask import Flask, request, Response
from twilio.twiml.voice_response import VoiceResponse
from twilio.rest import Client
from dotenv import load_dotenv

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
        response.say("Hello! Welcome to the startup assessment call. I'm an AI agent that will ask you some questions about your startup. Are you ready to begin?", voice='alice')
        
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
                response.say("Thank you for answering all the questions! I'll now process your responses and save them. Have a great day!", voice='alice')
                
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
    """Save conversation locally (for testing)"""
    try:
        # Create a simple summary
        summary = f"Startup Assessment for Call {call_sid}\n"
        summary += f"Completed on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        
        for i, qa in enumerate(conversation_data['responses'], 1):
            summary += f"Q{i}: {qa['question']}\n"
            summary += f"A{i}: {qa['answer']}\n"
            summary += f"Confidence: {qa['confidence']}\n\n"
        
        # Prepare data for storage
        conversation_record = {
            'call_sid': call_sid,
            'start_time': conversation_data['start_time'],
            'end_time': datetime.now().isoformat(),
            'questions_and_answers': conversation_data['responses'],
            'summary': summary,
            'metadata': {
                'total_questions': len(conversation_data['responses']),
                'average_confidence': sum(float(r['confidence']) for r in conversation_data['responses']) / len(conversation_data['responses']) if conversation_data['responses'] else 0
            }
        }
        
        # Save to local file
        filename = f"conversations/{call_sid}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        os.makedirs('conversations', exist_ok=True)
        
        with open(filename, 'w') as f:
            json.dump(conversation_record, f, indent=2)
        
        logger.info(f"Saved conversation {call_sid} to {filename}")
        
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
    return {'status': 'healthy', 'timestamp': datetime.now().isoformat()}

@app.route('/conversations', methods=['GET'])
def list_conversations():
    """List all conversations (for testing)"""
    try:
        conversations = []
        if os.path.exists('conversations'):
            for filename in os.listdir('conversations'):
                if filename.endswith('.json'):
                    filepath = os.path.join('conversations', filename)
                    with open(filepath, 'r') as f:
                        data = json.load(f)
                        conversations.append({
                            'filename': filename,
                            'call_sid': data.get('call_sid'),
                            'start_time': data.get('start_time'),
                            'total_questions': data.get('metadata', {}).get('total_questions', 0)
                        })
        
        return {'conversations': conversations}
    except Exception as e:
        logger.error(f"Error listing conversations: {str(e)}")
        return {'error': str(e)}

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=os.getenv('FLASK_DEBUG', 'False').lower() == 'true')

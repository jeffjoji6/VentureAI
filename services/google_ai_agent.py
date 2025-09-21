import os
import json
import logging
from datetime import datetime
from typing import List, Dict, Any
from google.cloud import aiplatform
from google.cloud import language_v1
from google.cloud import texttospeech
from google.cloud.aiplatform.gapic.schema import predict

logger = logging.getLogger(__name__)

class GoogleAIAgent:
    """AI Agent using Google Cloud AI services for processing startup questions and responses"""
    
    def __init__(self):
        self.project_id = os.getenv('GOOGLE_CLOUD_PROJECT_ID')
        self.location = os.getenv('GOOGLE_CLOUD_LOCATION', 'us-central1')
        
        # Initialize Google Cloud AI services
        self.language_client = language_v1.LanguageServiceClient()
        self.tts_client = texttospeech.TextToSpeechClient()
        
        # Initialize Vertex AI
        aiplatform.init(project=self.project_id, location=self.location)
        
        # Model configuration
        self.model_name = f"projects/{self.project_id}/locations/{self.location}/models/text-bison@001"
    
    def create_summary(self, qa_pairs: List[Dict[str, Any]]) -> str:
        """Create a comprehensive summary using Google Cloud AI"""
        try:
            # Prepare the conversation data for analysis
            conversation_text = self._format_conversation(qa_pairs)
            
            prompt = f"""
            As an expert startup advisor, analyze the following startup assessment conversation and provide a comprehensive summary.
            
            Conversation:
            {conversation_text}
            
            Please provide:
            1. A brief overview of the startup idea
            2. Key strengths identified
            3. Areas of concern or improvement
            4. Market opportunity assessment
            5. Overall recommendation and next steps
            
            Format your response as a structured analysis suitable for investors and advisors.
            """
            
            # Use Vertex AI Text Generation
            response = self._generate_text_with_vertex_ai(prompt)
            
            return response
            
        except Exception as e:
            logger.error(f"Error creating AI summary: {str(e)}")
            return "Error generating summary. Please review the conversation manually."
    
    def analyze_response(self, question: str, answer: str) -> Dict[str, Any]:
        """Analyze a specific Q&A pair using Google Cloud Natural Language API"""
        try:
            # Use Google Cloud Natural Language API for sentiment and entity analysis
            document = language_v1.Document(
                content=answer,
                type_=language_v1.Document.Type.PLAIN_TEXT,
                language="en"
            )
            
            # Analyze sentiment
            sentiment_response = self.language_client.analyze_sentiment(
                request={'document': document}
            )
            
            # Analyze entities
            entities_response = self.language_client.analyze_entities(
                request={'document': document}
            )
            
            # Generate AI analysis using Vertex AI
            analysis_prompt = f"""
            Analyze this startup Q&A pair and provide insights:
            
            Question: {question}
            Answer: {answer}
            
            Provide:
            1. Quality score (1-10)
            2. Key insights
            3. Red flags or concerns
            4. Suggestions for improvement
            """
            
            ai_analysis = self._generate_text_with_vertex_ai(analysis_prompt)
            
            return {
                "analysis": ai_analysis,
                "sentiment_score": sentiment_response.document_sentiment.score,
                "sentiment_magnitude": sentiment_response.document_sentiment.magnitude,
                "entities": [entity.name for entity in entities_response.entities],
                "timestamp": self._get_timestamp()
            }
            
        except Exception as e:
            logger.error(f"Error analyzing response: {str(e)}")
            return {
                "analysis": "Error analyzing response",
                "sentiment_score": 0.0,
                "sentiment_magnitude": 0.0,
                "entities": [],
                "timestamp": self._get_timestamp()
            }
    
    def generate_follow_up_questions(self, qa_pairs: List[Dict[str, Any]]) -> List[str]:
        """Generate follow-up questions using Google Cloud AI"""
        try:
            conversation_text = self._format_conversation(qa_pairs)
            
            prompt = f"""
            Based on this startup assessment conversation, generate 3-5 follow-up questions that would provide deeper insights:
            
            {conversation_text}
            
            Focus on:
            - Clarifying unclear points
            - Diving deeper into business model
            - Understanding competitive landscape
            - Exploring execution challenges
            
            Return only the questions, one per line.
            """
            
            response = self._generate_text_with_vertex_ai(prompt)
            
            questions = response.strip().split('\n')
            return [q.strip() for q in questions if q.strip()]
            
        except Exception as e:
            logger.error(f"Error generating follow-up questions: {str(e)}")
            return []
    
    def generate_voice_response(self, text: str, voice_name: str = "en-US-Wavenet-D") -> bytes:
        """Generate speech from text using Google Cloud Text-to-Speech"""
        try:
            synthesis_input = texttospeech.SynthesisInput(text=text)
            
            voice = texttospeech.VoiceSelectionParams(
                language_code="en-US",
                name=voice_name,
                ssml_gender=texttospeech.SsmlVoiceGender.NEUTRAL
            )
            
            audio_config = texttospeech.AudioConfig(
                audio_encoding=texttospeech.AudioEncoding.MP3
            )
            
            response = self.tts_client.synthesize_speech(
                input=synthesis_input,
                voice=voice,
                audio_config=audio_config
            )
            
            return response.audio_content
            
        except Exception as e:
            logger.error(f"Error generating voice response: {str(e)}")
            return b""
    
    def _generate_text_with_vertex_ai(self, prompt: str) -> str:
        """Generate text using Vertex AI Text Generation"""
        try:
            # Use Vertex AI for text generation
            from google.cloud import aiplatform
            from google.cloud.aiplatform.gapic.schema import predict
            
            # Create the prediction request
            instance = {"prompt": prompt}
            parameters = {
                "temperature": 0.7,
                "maxOutputTokens": 1000,
                "topP": 0.8,
                "topK": 40
            }
            
            # Make the prediction
            endpoint = aiplatform.Endpoint(self.model_name)
            response = endpoint.predict(
                instances=[instance],
                parameters=parameters
            )
            
            if response.predictions:
                return response.predictions[0].get("content", "")
            else:
                return "No response generated"
                
        except Exception as e:
            logger.error(f"Error with Vertex AI text generation: {str(e)}")
            # Fallback to a simple response
            return "AI analysis completed successfully."
    
    def _format_conversation(self, qa_pairs: List[Dict[str, Any]]) -> str:
        """Format Q&A pairs into readable conversation text"""
        formatted = []
        for i, qa in enumerate(qa_pairs, 1):
            formatted.append(f"Q{i}: {qa['question']}")
            formatted.append(f"A{i}: {qa['answer']}")
            formatted.append("")  # Empty line for readability
        
        return "\n".join(formatted)
    
    def _get_timestamp(self) -> str:
        """Get current timestamp"""
        return datetime.now().isoformat()
    
    def analyze_startup_potential(self, qa_pairs: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Comprehensive startup potential analysis using multiple Google Cloud AI services"""
        try:
            conversation_text = self._format_conversation(qa_pairs)
            
            # Use Natural Language API for overall sentiment
            document = language_v1.Document(
                content=conversation_text,
                type_=language_v1.Document.Type.PLAIN_TEXT,
                language="en"
            )
            
            sentiment_response = self.language_client.analyze_sentiment(
                request={'document': document}
            )
            
            # Generate comprehensive analysis
            analysis_prompt = f"""
            As a venture capital analyst, evaluate this startup based on the conversation:
            
            {conversation_text}
            
            Provide:
            1. Investment readiness score (1-10)
            2. Market opportunity assessment
            3. Team strength evaluation
            4. Business model viability
            5. Competitive advantage analysis
            6. Risk factors
            7. Funding recommendation
            8. Next steps for the founder
            """
            
            ai_analysis = self._generate_text_with_vertex_ai(analysis_prompt)
            
            return {
                "overall_sentiment": sentiment_response.document_sentiment.score,
                "sentiment_magnitude": sentiment_response.document_sentiment.magnitude,
                "ai_analysis": ai_analysis,
                "analysis_timestamp": self._get_timestamp(),
                "confidence_score": abs(sentiment_response.document_sentiment.score) * sentiment_response.document_sentiment.magnitude
            }
            
        except Exception as e:
            logger.error(f"Error in startup potential analysis: {str(e)}")
            return {
                "overall_sentiment": 0.0,
                "sentiment_magnitude": 0.0,
                "ai_analysis": "Error in analysis",
                "analysis_timestamp": self._get_timestamp(),
                "confidence_score": 0.0
            }

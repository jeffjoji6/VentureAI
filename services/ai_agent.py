import os
import json
import logging
import openai
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

class AIAgent:
    """AI Agent for processing startup questions and responses"""
    
    def __init__(self):
        openai.api_key = os.getenv('OPENAI_API_KEY')
        self.model = "gpt-3.5-turbo"
    
    def create_summary(self, qa_pairs: List[Dict[str, Any]]) -> str:
        """Create a comprehensive summary of the startup assessment"""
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
            
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert startup advisor with experience in venture capital and entrepreneurship."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=1000,
                temperature=0.7
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            logger.error(f"Error creating AI summary: {str(e)}")
            return "Error generating summary. Please review the conversation manually."
    
    def analyze_response(self, question: str, answer: str) -> Dict[str, Any]:
        """Analyze a specific Q&A pair for insights"""
        try:
            prompt = f"""
            Analyze this startup Q&A pair and provide insights:
            
            Question: {question}
            Answer: {answer}
            
            Provide:
            1. Quality score (1-10)
            2. Key insights
            3. Red flags or concerns
            4. Suggestions for improvement
            """
            
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a startup advisor analyzing founder responses."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=300,
                temperature=0.5
            )
            
            analysis = response.choices[0].message.content.strip()
            
            return {
                "analysis": analysis,
                "timestamp": self._get_timestamp()
            }
            
        except Exception as e:
            logger.error(f"Error analyzing response: {str(e)}")
            return {
                "analysis": "Error analyzing response",
                "timestamp": self._get_timestamp()
            }
    
    def generate_follow_up_questions(self, qa_pairs: List[Dict[str, Any]]) -> List[str]:
        """Generate follow-up questions based on the conversation"""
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
            
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a startup advisor generating insightful follow-up questions."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=300,
                temperature=0.7
            )
            
            questions = response.choices[0].message.content.strip().split('\n')
            return [q.strip() for q in questions if q.strip()]
            
        except Exception as e:
            logger.error(f"Error generating follow-up questions: {str(e)}")
            return []
    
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
        from datetime import datetime
        return datetime.now().isoformat()

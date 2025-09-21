import os
import json
import logging
from datetime import datetime
from google.cloud import storage
from google.cloud.exceptions import NotFound
from typing import Dict, Any, Optional, List

logger = logging.getLogger(__name__)

class GoogleCloudService:
    """Service for Google Cloud Storage operations"""
    
    def __init__(self):
        self.project_id = os.getenv('GOOGLE_CLOUD_PROJECT_ID')
        self.bucket_name = os.getenv('GOOGLE_CLOUD_BUCKET_NAME', f"{self.project_id}-startup-assessments")
        self.client = storage.Client(project=self.project_id)
        self._ensure_bucket_exists()
    
    def _ensure_bucket_exists(self):
        """Ensure the storage bucket exists, create if it doesn't"""
        try:
            bucket = self.client.bucket(self.bucket_name)
            if not bucket.exists():
                bucket = self.client.create_bucket(self.bucket_name, location='us-central1')
                logger.info(f"Created bucket: {self.bucket_name}")
            else:
                logger.info(f"Using existing bucket: {self.bucket_name}")
        except Exception as e:
            logger.error(f"Error ensuring bucket exists: {str(e)}")
            raise
    
    def save_conversation(self, filename: str, conversation_data: Dict[str, Any]) -> str:
        """Save conversation data to Google Cloud Storage"""
        try:
            bucket = self.client.bucket(self.bucket_name)
            blob = bucket.blob(filename)
            
            # Add metadata
            conversation_data['stored_at'] = datetime.now().isoformat()
            conversation_data['storage_location'] = f"gs://{self.bucket_name}/{filename}"
            
            # Convert to JSON and upload
            json_data = json.dumps(conversation_data, indent=2)
            blob.upload_from_string(json_data, content_type='application/json')
            
            # Set metadata
            blob.metadata = {
                'call_sid': conversation_data.get('call_sid', ''),
                'total_questions': str(conversation_data.get('metadata', {}).get('total_questions', 0)),
                'stored_at': conversation_data['stored_at']
            }
            blob.patch()
            
            logger.info(f"Saved conversation to: gs://{self.bucket_name}/{filename}")
            return f"gs://{self.bucket_name}/{filename}"
            
        except Exception as e:
            logger.error(f"Error saving conversation: {str(e)}")
            raise
    
    def save_transcription(self, call_sid: str, transcription_data: Dict[str, Any]) -> str:
        """Save transcription data to Google Cloud Storage"""
        try:
            filename = f"transcriptions/{call_sid}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            bucket = self.client.bucket(self.bucket_name)
            blob = bucket.blob(filename)
            
            # Add metadata
            transcription_data['stored_at'] = datetime.now().isoformat()
            transcription_data['storage_location'] = f"gs://{self.bucket_name}/{filename}"
            
            # Convert to JSON and upload
            json_data = json.dumps(transcription_data, indent=2)
            blob.upload_from_string(json_data, content_type='application/json')
            
            # Set metadata
            blob.metadata = {
                'call_sid': call_sid,
                'transcription_type': 'voice_call',
                'stored_at': transcription_data['stored_at']
            }
            blob.patch()
            
            logger.info(f"Saved transcription to: gs://{self.bucket_name}/{filename}")
            return f"gs://{self.bucket_name}/{filename}"
            
        except Exception as e:
            logger.error(f"Error saving transcription: {str(e)}")
            raise
    
    def get_conversation(self, filename: str) -> Optional[Dict[str, Any]]:
        """Retrieve conversation data from Google Cloud Storage"""
        try:
            bucket = self.client.bucket(self.bucket_name)
            blob = bucket.blob(filename)
            
            if not blob.exists():
                logger.warning(f"Conversation file not found: {filename}")
                return None
            
            content = blob.download_as_text()
            return json.loads(content)
            
        except Exception as e:
            logger.error(f"Error retrieving conversation: {str(e)}")
            return None
    
    def list_conversations(self, prefix: str = "conversations/") -> List[Dict[str, Any]]:
        """List all conversations in the bucket"""
        try:
            bucket = self.client.bucket(self.bucket_name)
            blobs = bucket.list_blobs(prefix=prefix)
            
            conversations = []
            for blob in blobs:
                if blob.name.endswith('.json'):
                    conversations.append({
                        'filename': blob.name,
                        'created': blob.time_created.isoformat(),
                        'size': blob.size,
                        'metadata': blob.metadata or {}
                    })
            
            return conversations
            
        except Exception as e:
            logger.error(f"Error listing conversations: {str(e)}")
            return []
    
    def delete_conversation(self, filename: str) -> bool:
        """Delete a conversation from Google Cloud Storage"""
        try:
            bucket = self.client.bucket(self.bucket_name)
            blob = bucket.blob(filename)
            
            if blob.exists():
                blob.delete()
                logger.info(f"Deleted conversation: {filename}")
                return True
            else:
                logger.warning(f"Conversation file not found for deletion: {filename}")
                return False
                
        except Exception as e:
            logger.error(f"Error deleting conversation: {str(e)}")
            return False

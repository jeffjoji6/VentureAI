import os
import json
import logging
from datetime import datetime
from google.cloud import speech
from google.cloud.speech import RecognitionConfig, RecognitionAudio, LongRunningRecognizeRequest
from typing import Dict, Any, List, Optional

logger = logging.getLogger(__name__)

class TranscriptionService:
    """Service for Google Cloud Speech-to-Text operations"""
    
    def __init__(self):
        self.client = speech.SpeechClient()
        self.project_id = os.getenv('GOOGLE_CLOUD_PROJECT_ID')
    
    def transcribe_audio_file(self, gcs_uri: str, language_code: str = 'en-US') -> Dict[str, Any]:
        """Transcribe an audio file from Google Cloud Storage"""
        try:
            # Configure audio
            audio = RecognitionAudio(uri=gcs_uri)
            
            # Configure recognition
            config = RecognitionConfig(
                encoding=RecognitionConfig.AudioEncoding.LINEAR16,
                sample_rate_hertz=8000,  # Twilio uses 8kHz
                language_code=language_code,
                enable_automatic_punctuation=True,
                enable_word_time_offsets=True,
                enable_speaker_diarization=True,
                diarization_speaker_count=2,  # Caller and AI agent
                model='phone_call'  # Optimized for phone calls
            )
            
            # Perform transcription
            operation = self.client.long_running_recognize(config, audio)
            response = operation.result(timeout=300)  # 5 minute timeout
            
            # Process results
            transcriptions = []
            for result in response.results:
                alternative = result.alternatives[0]
                transcriptions.append({
                    'transcript': alternative.transcript,
                    'confidence': alternative.confidence,
                    'words': [
                        {
                            'word': word.word,
                            'start_time': word.start_time.seconds + word.start_time.nanos / 1e9,
                            'end_time': word.end_time.seconds + word.end_time.nanos / 1e9
                        }
                        for word in alternative.words
                    ]
                })
            
            # Speaker diarization
            speakers = self._extract_speakers(response.results)
            
            return {
                'transcriptions': transcriptions,
                'speakers': speakers,
                'language_code': language_code,
                'transcribed_at': datetime.now().isoformat(),
                'source_file': gcs_uri
            }
            
        except Exception as e:
            logger.error(f"Error transcribing audio file {gcs_uri}: {str(e)}")
            return {
                'error': str(e),
                'transcribed_at': datetime.now().isoformat(),
                'source_file': gcs_uri
            }
    
    def transcribe_audio_bytes(self, audio_bytes: bytes, language_code: str = 'en-US') -> Dict[str, Any]:
        """Transcribe audio from bytes"""
        try:
            # Configure audio
            audio = RecognitionAudio(content=audio_bytes)
            
            # Configure recognition
            config = RecognitionConfig(
                encoding=RecognitionConfig.AudioEncoding.LINEAR16,
                sample_rate_hertz=8000,
                language_code=language_code,
                enable_automatic_punctuation=True,
                enable_word_time_offsets=True
            )
            
            # Perform transcription
            response = self.client.recognize(config, audio)
            
            # Process results
            transcriptions = []
            for result in response.results:
                alternative = result.alternatives[0]
                transcriptions.append({
                    'transcript': alternative.transcript,
                    'confidence': alternative.confidence,
                    'words': [
                        {
                            'word': word.word,
                            'start_time': word.start_time.seconds + word.start_time.nanos / 1e9,
                            'end_time': word.end_time.seconds + word.end_time.nanos / 1e9
                        }
                        for word in alternative.words
                    ]
                })
            
            return {
                'transcriptions': transcriptions,
                'language_code': language_code,
                'transcribed_at': datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error(f"Error transcribing audio bytes: {str(e)}")
            return {
                'error': str(e),
                'transcribed_at': datetime.now().isoformat()
            }
    
    def _extract_speakers(self, results: List[Any]) -> List[Dict[str, Any]]:
        """Extract speaker information from transcription results"""
        speakers = []
        current_speaker = None
        current_text = []
        
        for result in results:
            for word_info in result.alternatives[0].words:
                speaker_tag = word_info.speaker_tag
                
                if current_speaker is None:
                    current_speaker = speaker_tag
                    current_text = [word_info.word]
                elif speaker_tag == current_speaker:
                    current_text.append(word_info.word)
                else:
                    # Speaker changed, save previous speaker's text
                    speakers.append({
                        'speaker': current_speaker,
                        'text': ' '.join(current_text),
                        'start_time': word_info.start_time.seconds + word_info.start_time.nanos / 1e9,
                        'end_time': word_info.end_time.seconds + word_info.end_time.nanos / 1e9
                    })
                    
                    # Start new speaker
                    current_speaker = speaker_tag
                    current_text = [word_info.word]
        
        # Add the last speaker
        if current_speaker is not None and current_text:
            speakers.append({
                'speaker': current_speaker,
                'text': ' '.join(current_text),
                'start_time': 0,  # Will be updated with actual timing
                'end_time': 0
            })
        
        return speakers
    
    def get_transcription_summary(self, transcription_data: Dict[str, Any]) -> Dict[str, Any]:
        """Generate a summary of the transcription"""
        try:
            total_duration = 0
            total_words = 0
            confidence_scores = []
            
            for transcription in transcription_data.get('transcriptions', []):
                total_words += len(transcription.get('words', []))
                confidence_scores.append(transcription.get('confidence', 0))
                
                if transcription.get('words'):
                    last_word = transcription['words'][-1]
                    total_duration = max(total_duration, last_word.get('end_time', 0))
            
            average_confidence = sum(confidence_scores) / len(confidence_scores) if confidence_scores else 0
            
            return {
                'total_duration_seconds': total_duration,
                'total_words': total_words,
                'average_confidence': average_confidence,
                'speaker_count': len(transcription_data.get('speakers', [])),
                'language_code': transcription_data.get('language_code', 'unknown')
            }
            
        except Exception as e:
            logger.error(f"Error generating transcription summary: {str(e)}")
            return {
                'error': str(e),
                'total_duration_seconds': 0,
                'total_words': 0,
                'average_confidence': 0,
                'speaker_count': 0
            }

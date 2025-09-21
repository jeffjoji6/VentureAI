# 📋 How to Check Call Transcripts

## Overview

The Startup Assessment App automatically saves all call conversations as JSON files. Here's how to access and view them.

## 🚀 Quick Methods

### Method 1: Using the View Script (Recommended)

```bash
python view_transcripts.py
```

### Method 2: Using API Endpoints

#### List All Conversations

```bash
curl -s https://startup-assessment-app-839200730659.us-central1.run.app/conversations | python -m json.tool
```

#### View Specific Conversation

```bash
curl -s "https://startup-assessment-app-839200730659.us-central1.run.app/conversations/FILENAME.json" | python -m json.tool
```

## 📊 What's in Each Transcript

Each conversation file contains:

```json
{
  "call_sid": "CA91a30b6672de61c18c19e06475a4f1ed",
  "start_time": "2025-09-19T19:08:54.123456",
  "end_time": "2025-09-19T19:15:30.789012",
  "questions_and_answers": [
    {
      "question": "What is your startup idea and what problem does it solve?",
      "answer": "My startup is a food delivery app that solves the problem of long wait times",
      "confidence": "0.85",
      "timestamp": "2025-09-19T19:09:15.123456"
    }
  ],
  "summary": "Startup Assessment completed for call CA91a30b6672de61c18c19e06475a4f1ed. Total questions answered: 10.",
  "metadata": {
    "total_questions": 10,
    "average_confidence": 0.82,
    "assessment_timestamp": "2025-09-19T19:15:30.789012"
  }
}
```

## 🔍 Understanding the Data

### Key Fields:

- **`call_sid`**: Unique identifier for the call
- **`start_time`** / **`end_time`**: When the call started and ended
- **`questions_and_answers`**: Array of all Q&A pairs
- **`confidence`**: Speech recognition accuracy (0.0-1.0)
- **`summary`**: Brief overview of the assessment
- **`metadata`**: Statistics about the call

### Speech Recognition Confidence:

- **0.9-1.0**: Excellent recognition
- **0.7-0.9**: Good recognition
- **0.5-0.7**: Fair recognition
- **0.0-0.5**: Poor recognition

## 📁 File Naming Convention

Files are named: `{CALL_SID}_{YYYYMMDD}_{HHMMSS}.json`

Example: `CA91a30b6672de61c18c19e06475a4f1ed_20250919_190854.json`

## 🛠️ Advanced Usage

### Filter by Date

```bash
# List conversations from today
curl -s https://startup-assessment-app-839200730659.us-central1.run.app/conversations | jq '.conversations[] | select(.filename | contains("20250919"))'
```

### Extract Just the Q&A

```bash
curl -s "https://startup-assessment-app-839200730659.us-central1.run.app/conversations/FILENAME.json" | jq '.questions_and_answers[] | {question, answer, confidence}'
```

### Get Call Statistics

```bash
curl -s "https://startup-assessment-app-839200730659.us-central1.run.app/conversations/FILENAME.json" | jq '.metadata'
```

## 🔧 Troubleshooting

### No Conversations Found

- Make sure you've completed at least one call
- Check that the call completed successfully (all 10 questions answered)
- Verify the application is running

### Conversation Not Found Error

- The file might be from a previous deployment
- Try listing conversations first to see available files
- Check Cloud Run logs for any errors

### Low Confidence Scores

- This indicates speech recognition issues
- Consider speaking more clearly
- Check for background noise
- Ensure good phone connection

## 📈 Analytics

### Calculate Average Confidence

```bash
curl -s "https://startup-assessment-app-839200730659.us-central1.run.app/conversations/FILENAME.json" | jq '.metadata.average_confidence'
```

### Count Total Questions Answered

```bash
curl -s "https://startup-assessment-app-839200730659.us-central1.run.app/conversations/FILENAME.json" | jq '.metadata.total_questions'
```

### Get Call Duration

```bash
curl -s "https://startup-assessment-app-839200730659.us-central1.run.app/conversations/FILENAME.json" | jq '.start_time, .end_time'
```

## 🎯 Best Practices

1. **Regular Monitoring**: Check transcripts regularly to ensure quality
2. **Confidence Tracking**: Monitor speech recognition confidence scores
3. **Data Backup**: Consider backing up important conversations
4. **Privacy**: Be mindful of sensitive information in transcripts
5. **Analysis**: Use the data to improve the assessment questions

## 📞 Support

If you need help accessing transcripts or have questions about the data format, check:

- Cloud Run logs for any errors
- The application health endpoint: `/health`
- The conversations list endpoint: `/conversations`

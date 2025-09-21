# Startup Assessment Platform - Process Flow Diagram

## Visual Flowchart (Mermaid Syntax)

```mermaid
flowchart TD
    A[Startup Uploads Pitch Deck] --> B[Questionnaire Agent<br/>Analyzes for Information Gaps]
    B --> C[AI Interview Agent<br/>Schedules & Conducts Call]
    C --> D[Synthesis Agent<br/>Creates Comprehensive Deal Note]
    D --> E[Deal Screener Chatbot<br/>Filters Portfolio with NLP]
    E --> F[Deep Dive Analyst Chatbot<br/>Provides Instant Answers]

    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style C fill:#e8f5e8
    style D fill:#fff3e0
    style E fill:#fce4ec
    style F fill:#f1f8e9
```

## Text-Based Flowchart

```
┌─────────────────────────────────────────────────────────────────┐
│                    STARTUP ASSESSMENT PLATFORM                 │
│                         PROCESS FLOW                           │
└─────────────────────────────────────────────────────────────────┘

    ┌─────────────────┐
    │   STARTUP       │
    │  Uploads Pitch  │
    │     Deck        │
    └─────────┬───────┘
              │
              ▼
    ┌─────────────────┐
    │ QUESTIONNAIRE   │
    │     AGENT       │
    │ Analyzes for    │
    │ Information     │
    │     Gaps        │
    └─────────┬───────┘
              │
              ▼
    ┌─────────────────┐
    │   AI INTERVIEW  │
    │     AGENT       │
    │ Syncs Calendar  │
    │ Schedules Call  │
    │ Conducts        │
    │ Interview       │
    └─────────┬───────┘
              │
              ▼
    ┌─────────────────┐
    │  SYNTHESIS      │
    │     AGENT       │
    │ Fuses All Data  │
    │ Creates Deal    │
    │     Note        │
    └─────────┬───────┘
              │
              ▼
    ┌─────────────────┐
    │ DEAL SCREENER   │
    │   CHATBOT       │
    │ Filters         │
    │ Portfolio with  │
    │ Natural Language│
    └─────────┬───────┘
              │
              ▼
    ┌─────────────────┐
    │ DEEP DIVE       │
    │   ANALYST       │
    │   CHATBOT       │
    │ Provides        │
    │ Instant         │
    │ Specific        │
    │   Answers       │
    └─────────────────┘
```

## Step-by-Step Process Description

### 1. Ingest & Interrogate

- **Input**: Startup uploads pitch deck
- **Process**: Questionnaire Agent immediately analyzes the deck
- **Output**: Identified information gaps and missing data points

### 2. Launch AI Interview

- **Input**: Analysis results from step 1
- **Process**: Agent syncs with Google Calendar, schedules call, deploys AI interviewer
- **Output**: Professional interview transcript with founder

### 3. Architect the Deal Note

- **Input**: Pitch deck + web scraping data + AI interview transcript
- **Process**: Synthesis Agent fuses all data sources
- **Output**: Comprehensive Deal Note with complete startup profile

### 4. Command Your Pipeline

- **Input**: Complete portfolio of deal notes
- **Process**: Investor uses Deal Screener chatbot with natural language prompts
- **Output**: Filtered and ranked deals based on criteria

### 5. Master the Details

- **Input**: Selected deal from filtered results
- **Process**: Investor accesses dashboard and uses Deep Dive Analyst chatbot
- **Output**: Instant, specific answers to detailed questions

## Key Components

- **Questionnaire Agent**: Automated gap analysis
- **AI Interview Agent**: Calendar integration and interview automation
- **Synthesis Agent**: Data fusion and deal note creation
- **Deal Screener Chatbot**: Portfolio filtering with NLP
- **Deep Dive Analyst Chatbot**: Detailed Q&A system

## Data Flow

```
Pitch Deck → Gap Analysis → Interview Scheduling → Data Collection →
Synthesis → Deal Note → Portfolio Filtering → Deep Dive Analysis
```

## Technology Stack Integration

- **Google Calendar API**: For interview scheduling
- **AI/ML Models**: For interview automation and analysis
- **NLP Processing**: For natural language queries
- **Data Fusion**: For comprehensive deal note creation
- **Chatbot Interface**: For interactive portfolio management



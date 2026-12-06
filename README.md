# Lead Qualification & Response AI

An AI-powered lead management system developed for the Zyrelyx Global AI Hackathon. It analyzes incoming business inquiries, qualifies leads, generates personalized email responses, and automatically sends them through Gmail.

## Features

- **Google Forms Integration:** Collect business inquiries through Google Forms.
- **Automated Monitoring:** Detect new form submissions every 30 seconds.
- **AI Understanding Agent:** Extract business needs, pain points, and requested services.
- **AI Qualification Agent:** Evaluate lead score, priority, intent, budget fit, timeline, and service fit.
- **Decision Engine:** Recommend the appropriate next action for each lead.
- **AI Response Agent:** Generate personalized email responses based on lead information.
- **Automatic Email Sending:** Send responses through the Gmail API without manual approval.
- **Google Sheets Database:** Store lead details, qualification results, generated emails, and email statuses.
- **Streamlit Dashboard:** Monitor leads and email activity.
- **Duplicate Detection:** Prevent repeated processing of the same inquiry.
- **Error Handling:** Handle invalid email addresses and email sending failures.

## System Architecture

```text
Google Form
    |
    v
Google Sheets (Form Responses)
    |
    v
Python Form Monitor
    |
    v
Understanding Agent
    |
    v
Qualification Agent
    |
    v
Decision Engine
    |
    v
Response Agent
    |
    v
Gmail API (Automatic Email Sending)
    |
    v
Google Sheets (Lead Database)
    |
    v
Streamlit Dashboard
```

## Technology Stack

- Python 3.12
- Google Gemini API
- Google Gen AI SDK
- Pydantic
- Google Forms
- Google Sheets API
- Gmail API
- Streamlit
- Google OAuth 2.0
- Google Service Account

## Project Structure

```text
Lead-Qualification-Response-AI/
|
├── agents/
│   ├── understanding_agent.py
│   ├── qualification_agent.py
│   └── response_agent.py
│
├── core/
│   ├── decision_engine.py
│   ├── models.py
│   └── orchestrator.py
│
├── integrations/
│   ├── gemini_client.py
│   ├── form_reader.py
│   ├── google_sheets.py
│   └── gmail.py
│
├── utils/
│   └── logger.py
│
├── app.py
├── form_monitor.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd Lead-Qualification-Response-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
GOOGLE_APPLICATION_CREDENTIALS=google-credentials.json
GOOGLE_SHEET_ID=your_lead_database_sheet_id
SENDER_NAME=Your Name
SENDER_TITLE=AI Agents | Business Process Automation
FORM_RESPONSES_SHEET_ID=your_form_responses_sheet_id
```

### 5. Configure Google integrations

- Enable Google Sheets API and Gmail API in Google Cloud.
- Configure a Google service account and provide access to the required spreadsheets.
- Configure Gmail OAuth 2.0 credentials.
- Add the required Google credential files to the project root.
- Configure the Google Form to save responses to the designated response spreadsheet.

**Important:** Never upload API keys, OAuth tokens, service account credentials, or `.env` files to GitHub.

## Running the Application

### Start the automated Google Forms monitor

```bash
python form_monitor.py
```

The monitor checks for new submissions every 30 seconds and processes new leads automatically.

### Start the Streamlit dashboard

Open another terminal, activate the virtual environment, and run:

```bash
streamlit run app.py
```

The dashboard will be available at:

`http://localhost:8501`

## Email Processing

- Valid email addresses are processed through the Gmail API.
- Invalid or missing email addresses are skipped.
- Email execution statuses are recorded in Google Sheets.
- Gmail API acceptance is recorded as `Sent`; this does not independently confirm delivery to the recipient's inbox.
- Duplicate inquiries are prevented from being processed again.

## Project Scope

This project is a hackathon demonstration of an AI-powered lead qualification and automated response workflow. It uses Google Forms as the inquiry intake channel, Google Sheets for storage, Gmail for email communication, and Streamlit for monitoring.

## Author

**Farhan Dawood**
AI Agents | Business Process Automation
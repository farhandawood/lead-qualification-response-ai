# Technical Architecture & Setup Guide
## Lead Qualification & Response AI

**Project:** Lead Qualification & Response AI  
**Author:** Farhan Dawood  
**Purpose:** Zyrelyx Global AI Hackathon

## 1. Project Overview

Lead Qualification & Response AI is an AI-powered lead management workflow designed to help businesses understand incoming inquiries, evaluate lead quality, recommend the next action, and send personalized email responses automatically.

The current hackathon build demonstrates this workflow using Google Forms as the lead-intake channel. Google Forms is a demonstration input, not a limitation of the product concept. In a business deployment, the same processing workflow can be connected to the channels a business uses, such as website forms, email, Facebook, Instagram, or other systems, through suitable APIs, webhooks, or integration services. Each channel requires its own connection and configuration.

The system is intended to be customizable for different businesses. Business-specific configuration can include company information, products and services, target customers, qualification rules, response tone, and communication guidelines. The current demo uses sample business context/instructions; a real deployment should replace these with the individual business's approved information and knowledge sources. The current implementation should not be interpreted as already having live integrations with every social or messaging platform.

## Live Demo & Project Links

Judges can explore and test the Lead Qualification & Response AI through the following resources:

### Live Dashboard
[Open the Streamlit Dashboard](https://lead-qualification-response-ai.streamlit.app/)

View processed leads, AI qualification results, recommended actions, generated responses, and email execution statuses.

### Live Lead Submission Form
The full technical documentation, including the live demo intake form link, has been provided in the Additional Information section for judges.

Submit a test business inquiry to trigger the automated lead qualification and response workflow.

**Testing Instructions:**
1. Open the Google Form and submit a test lead with a valid email address you control.
2. The automated workflow will process the submission.
3. Check the dashboard for the lead's qualification results and generated response.
4. Check your test inbox for the personalized email.

Please allow a few minutes for the automated workflow to complete.

### Technical Walkthrough
Watch the Technical Walkthrough on YouTube: https://youtu.be/IFC_y8Gy7RY


## Hackathon Infrastructure vs. Business Deployment

The infrastructure used in this hackathon project demonstrates the functionality of the AI agent and is not intended to prescribe the technology stack for every business.

Google Forms, Google Apps Script, GitHub Actions, Google Sheets, and Streamlit are used as practical demonstration tools to collect test leads, trigger processing, execute the workflow, store results, and visualize activity.

For real-world business deployments, these demonstration components can be replaced with production-appropriate infrastructure based on the client's existing systems, requirements, security policies, integration needs, and expected workload.

The solution is designed around a reusable AI agent architecture rather than a fixed set of infrastructure tools. Its agents, business knowledge, qualification logic, communication tone, integrations, and deployment environment can be configured for each business.

The objective is to integrate with the business's existing operations wherever practical, rather than requiring every business to adopt the same technology stack.

## 2. Demonstration Architecture

### Live demonstration flow

1. A lead submits an inquiry through the Google Form.
2. Google Forms stores the submission in its linked Form Responses spreadsheet.
3. An installable Google Apps Script form-submit trigger calls the GitHub Actions workflow-dispatch API.
4. GitHub Actions starts the Python workflow in a hosted runner.
5. The form monitor reads new submissions and passes eligible leads to the orchestrator.
6. The AI agents analyze and qualify the lead.
7. The Decision Engine determines the recommended next action.
8. The Response Agent generates a personalized email.
9. For a valid email address, the Gmail API sends the response automatically, without a human approval step.
10. Lead details, analysis, generated response, and email execution status are saved in the lead database Google Sheet.
11. The Streamlit dashboard displays the processed lead records and activity.

### Architecture diagram

```text
Lead submits Google Form
          |
          v
Google Form Responses Sheet
          |
          v
Google Apps Script (on form submission)
          |
          v
GitHub Actions workflow_dispatch
          |
          v
Python form monitor / orchestrator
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
Gmail API -----> Personalized email
          |
          v
Lead Database (Google Sheets)
          |
          v
Streamlit Dashboard
```

The GitHub Actions workflow is started by the Apps Script event trigger in the live demonstration. A local monitoring mode is also available for development and testing. The deployed event-driven flow does not require the developer's computer to remain switched on.

## 3. AI Agent Responsibilities

| Component | Responsibility |
|---|---|
| Understanding Agent | Interprets the inquiry and extracts the lead's needs, pain points, and requested service. |
| Qualification Agent | Evaluates factors such as lead score, priority, intent, budget fit, timeline, and service fit. |
| Decision Engine | Uses the structured analysis to recommend the next action. |
| Response Agent | Creates a relevant, personalized email based on the lead information and configured business context. |
| Orchestrator | Coordinates the agents and workflow stages. |

The system uses structured data models to keep agent outputs consistent across the workflow.

## 4. Technology Stack

| Technology | Use |
|---|---|
| Python 3.12 | Backend and workflow orchestration |
| Google Gemini API / Google Gen AI SDK | AI-powered understanding, qualification, and response generation |
| Pydantic | Structured data validation |
| Google Forms | Demonstration lead-intake channel |
| Google Apps Script | Event-based trigger from form submission |
| GitHub Actions | Hosted execution of the Python workflow |
| Google Sheets API | Reading form responses and storing processed lead records |
| Gmail API / OAuth 2.0 | Sending personalized email responses |
| Google Service Account | Authorized spreadsheet access |
| Streamlit | Lead monitoring dashboard |

## 5. Repository Structure

```text
Lead-Qualification-Response-AI/
├── agents/
│   ├── understanding_agent.py
│   ├── qualification_agent.py
│   └── response_agent.py
├── core/
│   ├── decision_engine.py
│   ├── models.py
│   └── orchestrator.py
├── integrations/
│   ├── gemini_client.py
│   ├── form_reader.py
│   ├── google_sheets.py
│   └── gmail.py
├── utils/
│   └── logger.py
├── .github/
│   └── workflows/
│       └── lead-monitor.yml
├── app.py
├── form_monitor.py
├── requirements.txt
└── README.md
```

## 6. Error Handling and Safeguards

- **Missing or invalid email:** Email sending is skipped when the lead does not have a usable email address.
- **Duplicate submissions:** Duplicate detection helps prevent the same inquiry from being processed repeatedly.
- **Email execution errors:** Gmail API failures are handled by the workflow and the email execution status is recorded for tracking.
- **Execution visibility:** GitHub Actions provides run logs for inspecting workflow execution and failures.
- **Structured results:** Pydantic models help validate the structured data exchanged between workflow components.
- **Credential protection:** API keys, OAuth tokens, and service-account credentials are stored as environment variables or GitHub Secrets and must not be committed to the public repository.
- **Email status meaning:** A `Sent` status means the Gmail API accepted the send request. It is not independent proof that the recipient's mail server delivered the message or that the email reached the inbox.

## 7. Business Customization and Multi-Channel Deployment

The solution is designed as a reusable workflow that can be adapted to different businesses rather than being limited to one industry.

A business-specific setup can configure:

- Company profile, services, products, and operating information.
- Approved business knowledge and frequently asked questions.
- Ideal customer profile and lead qualification criteria.
- Budget, urgency, and service-fit rules.
- Brand voice, email tone, and communication guidelines.
- Response boundaries, including information the agent must not invent or promise.

The current demonstration uses Google Forms to provide test inquiries and sample business context for the agents. For a production deployment, the business's own verified information should be supplied as the agent's reference context. If a larger or frequently changing knowledge base is required, an appropriate document retrieval or knowledge-base integration can be added and tested.

Potential intake integrations include:

- Website contact and quote-request forms.
- Shared business email inboxes.
- Facebook and Instagram lead or messaging integrations, subject to platform permissions and API availability.
- CRM systems and other business applications.
- Other sources that can send data through an API or webhook.

Each channel needs an appropriate connector, authentication, field mapping, and testing. These are integration options for adapting the solution; they are not claimed as already connected in the current hackathon demo.

## 8. Setup Requirements

To run the project locally, prepare:

- Python 3.12.
- A Google Gemini API key.
- Google Cloud project with the required Google Sheets and Gmail APIs enabled.
- Google service-account credentials with access to the required spreadsheets.
- Gmail OAuth 2.0 credentials and an authorized sender account.
- The IDs of the lead database and Form Responses spreadsheets.

### Local installation

Clone the repository:

```bash
git clone https://github.com/farhandawood/lead-qualification-response-ai.git
cd lead-qualification-response-ai
```

Create and activate a virtual environment on Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure the required environment variables and Google credentials using the variable names expected by the current application configuration. Do not commit `.env`, credential JSON files, OAuth tokens, or API keys.

### Run locally

Run the Streamlit dashboard:

```bash
streamlit run app.py
```

For local form-monitor testing:

```bash
python form_monitor.py
```

The live hackathon demonstration uses the GitHub Actions workflow and the Google Apps Script form-submit trigger. The repository's workflow file and application configuration should be consulted for the exact deployed environment variables and secrets.

## 9. Live Workflow Configuration

The deployed demonstration requires:

1. A Google Form linked to a Form Responses spreadsheet.
2. A Google Apps Script project attached to that spreadsheet.
3. A script property named `GITHUB_TOKEN` containing a GitHub fine-grained token with Actions write permission for this repository.
4. An installable spreadsheet **On form submit** trigger for the `triggerWorkflow` handler.
5. GitHub repository secrets for the Gemini API key, spreadsheet IDs, Google service-account JSON, and Gmail OAuth token JSON, using the names referenced in `.github/workflows/lead-monitor.yml`.
6. A deployed Streamlit dashboard connected to the lead database.

The token and credential values must remain private. Only secret names and setup instructions should be shared in public documentation.

## 10. Testing the Demonstration

A basic end-to-end test is:

1. Submit a test inquiry through the Google Form using a test email address that you control.
2. Confirm that the form response appears in the Form Responses spreadsheet.
3. Confirm that the Apps Script trigger starts a GitHub Actions run.
4. Inspect the run logs and confirm that the lead passes through the agent workflow.
5. Confirm that the structured qualification results and generated response are recorded in the lead database.
6. For a valid test email, confirm that Gmail accepts the send request and that the email arrives at the test inbox.
7. Refresh the Streamlit dashboard and confirm that the processed lead appears.
8. Test an invalid or missing email and confirm that sending is skipped.
9. Test a duplicate submission and confirm that duplicate protection behaves as expected.

## 11. Current Demonstration Scope

The hackathon build demonstrates an operational lead-intake-to-email-response workflow using Google Forms, Google Sheets, Apps Script, GitHub Actions, Gemini, Gmail, and Streamlit.

It demonstrates the core processing and automation pattern. Connecting additional channels, deploying a business-specific knowledge source, and configuring each company's qualification and communication policies are implementation steps for each business deployment.

---

**Source code:** https://github.com/farhandawood/lead-qualification-response-ai

**Note:** Keep all credentials private. Never place API keys, OAuth tokens, service-account JSON, or private customer data in this documentation or public repository.

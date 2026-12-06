
import json

from integrations.gemini_client import generate_text
from core.models import LeadInput, LeadUnderstanding


def understand_lead(lead: LeadInput) -> LeadUnderstanding:
    prompt = f"""
You are an AI Lead Understanding Agent.

Analyze the incoming lead and extract its business context.


Lead information:
Name: {lead.name}
Email: {lead.email}
Company: {lead.company or "Not provided"}
Website: {lead.website or "Not provided"}
Message: {lead.message}
Source: {lead.source or "Not provided"}
Budget: {lead.budget or "Not provided"}
Expected Timeline: {lead.timeline or "Not provided"}


1. Industry
2. Business type
3. Main need
4. Pain points
5. Requested service
6. Budget information
7. Expected timeline
8. A concise summary

Return ONLY valid JSON with these exact fields:
{{
    "industry": "string",
    "business_type": "string",
    "main_need": "string",
    "pain_points": ["string"],
    "requested_service": "string",
    "summary": "string"
}}

Do not invent information that the lead has not provided.
Use "Unknown" where information cannot be determined.
"""

    response = generate_text(prompt)

    try:
        data = json.loads(response)
        return LeadUnderstanding.model_validate(data)

    except (json.JSONDecodeError, ValueError) as error:
        raise ValueError(
            f"Lead Understanding Agent returned invalid data: {error}"
        ) from error

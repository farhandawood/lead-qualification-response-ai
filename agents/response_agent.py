
import json
import os

from dotenv import load_dotenv

from integrations.gemini_client import generate_text
from core.models import (
    LeadInput,
    LeadUnderstanding,
    LeadQualification,
    LeadDecision,
    GeneratedResponse
)


load_dotenv()

SENDER_NAME = os.getenv("SENDER_NAME", "Farhan Dawood")
SENDER_TITLE = os.getenv(
    "SENDER_TITLE",
    "AI Agents | Business Process Automation"
)


def generate_lead_response(
    lead: LeadInput,
    understanding: LeadUnderstanding,
    qualification: LeadQualification,
    decision: LeadDecision
) -> GeneratedResponse:

    signature = (
        f"Best regards,\n"
        f"{SENDER_NAME}\n"
        f"{SENDER_TITLE}"
    )

    prompt = f"""
You are a professional business email communication agent.

Your task is to generate a personalized email response to an
incoming business lead.

ORIGINAL LEAD:
{lead.model_dump_json(indent=2)}

LEAD UNDERSTANDING:
{understanding.model_dump_json(indent=2)}

QUALIFICATION:
{qualification.model_dump_json(indent=2)}

DECISION:
{decision.model_dump_json(indent=2)}

VERIFIED SENDER IDENTITY:
Name: {SENDER_NAME}
Professional Title: {SENDER_TITLE}

REQUIRED EMAIL RULES:

1. Address the lead using their first name.
2. Acknowledge the specific need or problem they described.
3. Adapt the response to the recommended decision.
4. Ask relevant questions when more information is needed.
5. Keep the tone natural, professional, helpful, and concise.
6. Do not mention internal scores or qualification reasoning.
7. Do not invent pricing, guarantees, timelines, results, or promises.
8. Do not invent company names, clients, experience, capabilities,
   specializations, or services.
9. Do not claim "we specialize", "we regularly help", or
   "this is what we do" unless explicitly supported by verified
   sender information.
10. Do not assume that the sender's business has capabilities
    beyond the verified professional title above.
11. Never include placeholders such as [Your Name],
    [Your Company], or [Company Name].
12. Do not invent a meeting date or promise a follow-up.
13. Do not claim that the email has already been sent.
14. Include this exact signature at the end of the email body:
15. Consider the lead's provided budget and expected timeline
    when personalizing the response.
16. If budget or timeline is not provided, do not make assumptions
    or ask unnecessary questions about information already supplied.

{signature}

15. Return only valid JSON with these exact fields:

{{
    "subject": "Email subject",
    "body": "Complete email body"
}}
"""

    response = generate_text(prompt).strip()

    # Remove Markdown code fences if Gemini includes them.
    if response.startswith("```"):
        response = response.split("\n", 1)[1]
        response = response.rsplit("```", 1)[0].strip()

    try:
        data = json.loads(response)
        generated = GeneratedResponse.model_validate(data)

        # Prevent unfinished placeholders from reaching Gmail.
        forbidden_placeholders = [
            "[your name]",
            "[your company]",
            "[company name]",
            "[your business]"
        ]

        email_content = (
            generated.subject + "\n" + generated.body
        ).lower()

        if any(
            placeholder in email_content
            for placeholder in forbidden_placeholders
        ):
            raise ValueError(
                "Generated email contains unfinished placeholders."
            )

        if not generated.subject.strip() or not generated.body.strip():
            raise ValueError("Generated email is incomplete.")

        return generated

    except (json.JSONDecodeError, ValueError) as error:
        raise ValueError(
            f"Response Generation Agent returned invalid data: {error}"
        ) from error

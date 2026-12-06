
import json

from integrations.gemini_client import generate_text
from core.models import LeadInput, LeadUnderstanding, LeadQualification


def qualify_lead(
    lead: LeadInput,
    understanding: LeadUnderstanding
) -> LeadQualification:

    prompt = f"""
You are an AI Lead Qualification Agent.

Evaluate the lead using the information provided.

ORIGINAL LEAD:
{lead.model_dump_json(indent=2)}

BUDGET PROVIDED BY LEAD:
{lead.budget or "Not provided"}

EXPECTED TIMELINE:
{lead.timeline or "Not provided"}

LEAD UNDERSTANDING:
{understanding.model_dump_json(indent=2)}

Evaluate these factors:

1. Score: 0-100 based on business need, intent, service fit,
   urgency, and available budget information.
2. Priority: High, Medium, or Low.
3. Intent: High, Medium, or Low.
4. Budget fit: Good, Unclear, or Poor.
5. Timeline: Immediate, Short-term, Long-term, or Unclear.
6. Service fit: Good, Partial, or Poor.


IMPORTANT RULES:
- Evaluate budget using the actual information provided by the lead.
- If budget is not mentioned, use Unclear.
- Evaluate timeline using the lead's selected expected timeline.
- If timeline is not mentioned, use Unclear.
- Map "Immediately" to Immediate.
- Map "Within 1 month" to Short-term.
- Map "Within 3 months" to Short-term.
- Map "Just exploring" to Long-term.
- Do not invent budget or timeline information.
- A clear business problem indicates need, not necessarily immediate purchase intent.
- Base the score on evidence, not assumptions.
- Explain the reasoning behind your evaluation.


Return ONLY valid JSON using these exact fields:
{{
    "score": 0,
    "priority": "Medium",
    "intent": "Medium",
    "budget_fit": "Unclear",
    "timeline": "Unclear",
    "service_fit": "Good",
    "reasoning": "Explanation of qualification"
}}
"""

    response = generate_text(prompt)

    try:
        data = json.loads(response)
        return LeadQualification.model_validate(data)

    except (json.JSONDecodeError, ValueError) as error:
        raise ValueError(
            f"Lead Qualification Agent returned invalid data: {error}"
        ) from error

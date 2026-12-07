
import json

from integrations.gemini_client import generate_text
from core.models import LeadInput, LeadUnderstanding, LeadQualification


def qualify_lead(
    lead: LeadInput,
    understanding: LeadUnderstanding
) -> LeadQualification:

    prompt = f"""
You are an AI Lead Qualification Agent.

Evaluate the lead using only the information provided.

ORIGINAL LEAD:
{lead.model_dump_json(indent=2)}

BUDGET PROVIDED BY LEAD:
{lead.budget or "Not provided"}

EXPECTED TIMELINE:
{lead.timeline or "Not provided"}

LEAD UNDERSTANDING:
{understanding.model_dump_json(indent=2)}

Evaluate these factors:

1. Score: 0-100 based on business need, purchase intent,
   service fit, urgency, and available budget evidence.
2. Priority: High, Medium, or Low.
3. Intent: High, Medium, or Low.
4. Budget fit: Good, Unclear, or Poor.
5. Timeline: Immediate, Short-term, Long-term, or Unclear.
6. Service fit: Good, Partial, or Poor.

IMPORTANT RULES:

BUDGET:
- If budget is not provided, use Unclear.
- If budget is provided but no verified service pricing,
  minimum budget, or pricing criteria are configured,
  use Unclear.
- Never assume a lead's budget fits our services.
- Never invent service prices, pricing tiers, or budget limits.
- Use Good or Poor only when explicit, verified pricing
  criteria are available and support that evaluation.
- A provided budget alone does not prove budget fit.

TIMELINE:
- Evaluate using the lead's actual selected timeline.
- If not provided, use Unclear.
- Map "Immediately" to Immediate.
- Map "Within 1 month" to Short-term.
- Map "Within 3 months" to Short-term.
- Map "Just exploring" to Long-term.
- Do not invent urgency.

OTHER QUALIFICATION RULES:
- A clear business problem indicates need, not necessarily
  immediate purchase intent.
- Evaluate intent using explicit buying signals.
- Evaluate service fit against the services actually requested.
- Base the score on evidence, not assumptions.
- Do not let an unclear budget automatically disqualify
  an otherwise suitable lead.
- Explain the reasoning behind your evaluation.
- Return only values allowed by the specified categories.

Return ONLY valid JSON using these exact fields:
{{
    "score": 0,
    "priority": "Medium",
    "intent": "Medium",
    "budget_fit": "Unclear",
    "timeline": "Unclear",
    "service_fit": "Good",
    "reasoning": "Evidence-based qualification explanation"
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

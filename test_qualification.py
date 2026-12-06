
from core.models import LeadInput
from agents.understanding_agent import understand_lead
from agents.qualification_agent import qualify_lead


lead = LeadInput(
    name="John Smith",
    email="john@example.com",
    company="ABC HVAC",
    website="https://abchvac.com",
    message=(
        "We receive many customer inquiries but struggle "
        "to respond quickly and follow up with potential customers. "
        "We need an automated lead management solution."
    ),
    source="Website"
)

# Agent 1: Understand the lead
understanding = understand_lead(lead)

# Agent 2: Qualify the lead
qualification = qualify_lead(lead, understanding)

print("\n--- LEAD QUALIFICATION RESULTS ---")
print(qualification.model_dump_json(indent=2))

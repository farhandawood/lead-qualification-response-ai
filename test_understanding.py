
from core.models import LeadInput
from agents.understanding_agent import understand_lead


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

result = understand_lead(lead)

print("\n--- LEAD UNDERSTANDING RESULTS ---")
print(result.model_dump_json(indent=2))

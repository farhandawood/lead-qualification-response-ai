
from core.models import LeadInput
from agents.understanding_agent import understand_lead
from agents.qualification_agent import qualify_lead
from core.decision_engine import make_lead_decision
from agents.response_agent import generate_lead_response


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

# Step 1: Understand the lead
understanding = understand_lead(lead)

# Step 2: Qualify the lead
qualification = qualify_lead(lead, understanding)

# Step 3: Make a decision
decision = make_lead_decision(qualification)

# Step 4: Generate personalized response
generated_response = generate_lead_response(
    lead,
    understanding,
    qualification,
    decision
)

print("\n--- GENERATED EMAIL ---")
print(generated_response.model_dump_json(indent=2))

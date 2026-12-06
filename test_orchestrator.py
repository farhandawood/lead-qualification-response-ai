from core.models import LeadInput
from core.orchestrator import process_lead


lead = LeadInput(
    name="John Smith",
    email="john@abchvac.com",
    company="ABC HVAC",
    website="https://abchvac.com",
    message=(
        "We are struggling to respond quickly to incoming "
        "customer inquiries and follow up with potential customers. "
        "We need a better way to manage our leads."
    ),
    source="Website"
)

result = process_lead(lead)

print("\n========== LEAD UNDERSTANDING ==========")
print(result["understanding"].model_dump_json(indent=2))

print("\n========== LEAD QUALIFICATION ==========")
print(result["qualification"].model_dump_json(indent=2))

print("\n========== BUSINESS DECISION ==========")
print(result["decision"].model_dump_json(indent=2))

print("\n========== GENERATED RESPONSE ==========")
print(result["generated_response"].model_dump_json(indent=2))
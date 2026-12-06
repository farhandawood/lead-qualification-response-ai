
from core.models import LeadInput
from core.orchestrator import process_and_send_lead


lead = LeadInput(
    name="Farhan",
    email="tools.farhan@gmail.com",
    company="AI Automation Demo",
    website="https://example.com",
    message=(
        "We are testing an AI-powered lead qualification "
        "and automated email response system. We want to "
        "understand how incoming leads can be analyzed, "
        "qualified, and answered automatically."
    ),
    source="System Test"
)

print("\nTesting duplicate protection...")

result = process_and_send_lead(lead)

print("\n========== TEST RESULT ==========")
print("Duplicate:", result.get("duplicate"))
print("Lead ID:", result["lead_id"])
print("Existing Row:", result["row_number"])
print("Email Status:", result["email_status"])

assert result["duplicate"] is True
assert result["email_status"] == "Sent"

print("\nTEST PASSED: Duplicate processing and sending blocked.")

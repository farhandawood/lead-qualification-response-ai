
from core.models import LeadInput
from integrations.google_sheets import find_duplicate_lead


lead = LeadInput(
    name="Farhan",
    email="tools.farhan@gmail.com",
    company="AI Automation Demo",
    message=(
        "We are testing an AI-powered lead qualification "
        "and automated email response system. We want to "
        "understand how incoming leads can be analyzed, "
        "qualified, and answered automatically."
    ),
    source="System Test"
)

print("\nChecking for duplicate lead...")

result = find_duplicate_lead(lead)

if result:
    print("Duplicate detected!")
    print("Existing Lead ID:", result["lead_id"])
    print("Existing Row:", result["row_number"])
    print("Email Status:", result["email_status"])
else:
    print("No duplicate found.")

assert result is not None

print("\nTEST PASSED: Duplicate lead detected.")

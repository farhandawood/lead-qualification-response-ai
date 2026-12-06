
from core.models import LeadInput
from core.orchestrator import process_and_send_lead


lead = LeadInput(
    name="Test Lead",
    email="invalid-email",
    company="Test Company",
    message=(
        "We need help automating our incoming customer "
        "inquiries and lead follow-ups."
    ),
    source="System Test"
)

print("\nTesting invalid email handling...")

result = process_and_send_lead(lead)

print("\n========== TEST RESULT ==========")
print("Lead ID:", result["lead_id"])
print("Google Sheets Row:", result["row_number"])
print("Email Status:", result["email_status"])
print("Email Error:", result.get("email_error"))

assert result["email_status"] == "Skipped"

print("\nTEST PASSED: Invalid email was not sent.")

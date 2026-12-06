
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

print("\nStarting automatic lead workflow...")

result = process_and_send_lead(lead)

print("\n========== WORKFLOW RESULT ==========")
print("Lead ID:", result["lead_id"])
print("Google Sheets Row:", result["row_number"])
print("Decision:", result["decision"].action)
print("Email Status:", result["email_status"])

if result.get("gmail_message_id"):
    print("Gmail Message ID:", result["gmail_message_id"])

if result.get("email_error"):
    print("Email Error:", result["email_error"])

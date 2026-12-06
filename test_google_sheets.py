from core.models import LeadInput
from core.orchestrator import process_lead
from integrations.google_sheets import save_lead_to_sheet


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

print("\nProcessing lead...")

result = process_lead(lead)

print("\nSaving lead to Google Sheets...")

lead_id = save_lead_to_sheet(result)

print("\n========== GOOGLE SHEETS RESULT ==========")
print("Lead saved successfully!")
print("Lead ID:", lead_id)

from integrations.form_reader import get_form_submissions
from core.orchestrator import process_and_send_lead


submissions = get_form_submissions()

print("\n--- GOOGLE FORMS WORKFLOW TEST ---")
print("Submissions found:", len(submissions))

for submission in submissions:

    row_number = submission["row_number"]
    lead = submission["lead"]

    print(
        f"\nProcessing Form Row {row_number}: "
        f"{lead.name} | {lead.email}"
    )

    result = process_and_send_lead(lead)

    print("Email Status:", result["email_status"])

    if result.get("duplicate"):
        print("Duplicate detected. No email sent again.")

    elif result["email_status"] == "Sent":
        print("Gmail Message ID:", result["gmail_message_id"])

    elif result.get("email_error"):
        print("Details:", result["email_error"])

print("\nWorkflow test completed.")

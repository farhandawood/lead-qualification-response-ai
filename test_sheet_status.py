
from integrations.google_sheets import update_email_status

print("Updating email status...")

update_email_status(
    row_number=2,
    status="Sending"
)

print("Email status updated successfully!")

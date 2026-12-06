from integrations.gmail import send_email

print("Sending test email...")

message_id = send_email(
    recipient="tools.farhan@gmail.com",
    subject="Gmail API Test - Lead Qualification AI",
    body=(
        "Hello,\n\n"
        "This is a test email sent automatically through "
        "the Gmail API for the Lead Qualification AI project.\n\n"
        "Gmail integration is working successfully."
    )
)

print("\nEmail sent successfully!")
print("Gmail Message ID:", message_id)
from integrations.gmail import get_gmail_service


print("Connecting to Gmail...")

service = get_gmail_service()

print("\nGmail authentication successful!")
print("Gmail API service is ready.")
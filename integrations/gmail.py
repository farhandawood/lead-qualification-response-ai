import json
import os
import base64
from email.message import EmailMessage
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception
)

from utils.logger import get_logger


logger = get_logger(__name__)

PROJECT_ROOT = Path(__file__).resolve().parents[1]

CREDENTIALS_FILE = PROJECT_ROOT / "gmail-oauth-credentials.json"
TOKEN_FILE = PROJECT_ROOT / "token.json"

SCOPES = [
    "https://www.googleapis.com/auth/gmail.send"
]



def get_gmail_service():
    credentials = None
    github_token = os.getenv("GMAIL_TOKEN_JSON")

    if github_token:
        credentials = Credentials.from_authorized_user_info(
            json.loads(github_token),
            SCOPES
        )
    elif TOKEN_FILE.exists():
        credentials = Credentials.from_authorized_user_file(
            str(TOKEN_FILE),
            SCOPES
        )

    if credentials and not credentials.has_scopes(SCOPES):
        raise ValueError("Gmail token has insufficient permissions.")

    if credentials and credentials.expired and credentials.refresh_token:
        try:
            credentials.refresh(Request())
        except Exception as error:
            logger.exception("Gmail token refresh failed.")
            raise RuntimeError(
                "Unable to refresh Gmail authentication."
            ) from error

    if not credentials or not credentials.valid:
        if github_token:
            raise RuntimeError(
                "GitHub Gmail token is invalid or expired. "
                "Check GMAIL_TOKEN_JSON."
            )

        if not CREDENTIALS_FILE.exists():
            raise FileNotFoundError(
                f"Gmail OAuth credentials not found: {CREDENTIALS_FILE}"
            )

        flow = InstalledAppFlow.from_client_secrets_file(
            str(CREDENTIALS_FILE),
            SCOPES
        )

        credentials = flow.run_local_server(
            port=0,
            access_type="offline",
            prompt="consent"
        )

    TOKEN_FILE.write_text(
        credentials.to_json(),
        encoding="utf-8"
    )

    service = build(
        "gmail",
        "v1",
        credentials=credentials
    )

    logger.info("Gmail API authentication successful.")

    return service


def is_retryable_gmail_error(error):
    if not isinstance(error, HttpError):
        return False

    return error.resp.status in (429, 500, 502, 503, 504)


@retry(
    retry=retry_if_exception(is_retryable_gmail_error),
    wait=wait_exponential(multiplier=1, min=2, max=10),
    stop=stop_after_attempt(3),
    reraise=True
)
def send_email(
    recipient: str,
    subject: str,
    body: str
) -> str:

    if not recipient or "@" not in recipient:
        raise ValueError("A valid recipient email is required.")

    service = get_gmail_service()

    message = EmailMessage()
    message["To"] = recipient
    message["Subject"] = subject
    message.set_content(body)

    encoded_message = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode()

    result = service.users().messages().send(
        userId="me",
        body={"raw": encoded_message}
    ).execute()

    message_id = result.get("id")

    if not message_id:
        raise ValueError("Gmail did not return a message ID.")

    logger.info(
        "Email accepted by Gmail. Recipient: %s | Message ID: %s",
        recipient,
        message_id
    )

    return message_id

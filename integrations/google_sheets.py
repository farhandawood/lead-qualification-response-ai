import os
import re
import uuid
import json

from pathlib import Path
from datetime import datetime, timezone

import streamlit as st
from dotenv import load_dotenv
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

from utils.logger import get_logger


load_dotenv()

logger = get_logger(__name__)

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets"
]


def get_streamlit_secret(key, default=None):
    try:
        return st.secrets.get(key, default)
    except Exception:
        return default


SPREADSHEET_ID = (
    os.getenv("GOOGLE_SHEET_ID")
    or get_streamlit_secret("GOOGLE_SHEET_ID")
)

if not SPREADSHEET_ID:
    raise ValueError("GOOGLE_SHEET_ID is missing from environment or Streamlit secrets.")


service_account_json = os.getenv("GOOGLE_SERVICE_ACCOUNT_JSON")

if service_account_json:
    credentials = Credentials.from_service_account_info(
        json.loads(service_account_json),
        scopes=SCOPES
    )

else:
    service_account_info = get_streamlit_secret("gcp_service_account")

    if service_account_info:
        credentials = Credentials.from_service_account_info(
            dict(service_account_info),
            scopes=SCOPES
        )
    else:
        PROJECT_ROOT = Path(__file__).resolve().parents[1]

        credentials_path = Path(
            os.getenv(
                "GOOGLE_APPLICATION_CREDENTIALS",
                "google-credentials.json"
            )
        )

        if not credentials_path.is_absolute():
            credentials_path = PROJECT_ROOT / credentials_path

        if not credentials_path.exists():
            raise FileNotFoundError(
                "Google service account credentials are missing."
            )

        credentials = Credentials.from_service_account_file(
            str(credentials_path),
            scopes=SCOPES
        )

    credentials = Credentials.from_service_account_file(
        str(credentials_path),
        scopes=SCOPES
    )


sheets_service = build(
    "sheets",
    "v4",
    credentials=credentials
)


def save_lead_to_sheet(result: dict) -> dict:
    lead = result["lead"]
    understanding = result["understanding"]
    qualification = result["qualification"]
    decision = result["decision"]
    generated_response = result["generated_response"]

    lead_id = str(uuid.uuid4())
    created_at = datetime.now(timezone.utc).isoformat()

    row = [
        lead_id,
        lead.name,
        lead.email,
        lead.company or "",
        lead.website or "",
        lead.message,
        lead.source or "",
        understanding.industry,
        understanding.business_type,
        understanding.main_need,
        ", ".join(understanding.pain_points),
        understanding.requested_service,
        understanding.summary,
        qualification.score,
        qualification.priority,
        qualification.intent,
        qualification.budget_fit,
        qualification.timeline,
        qualification.service_fit,
        qualification.reasoning,
        decision.action,
        decision.reason,
        generated_response.subject,
        generated_response.body,
        "Pending Send",
        created_at,
        "",
        "",
        ""
    ]

    try:
        response = (
            sheets_service.spreadsheets()
            .values()
            .append(
                spreadsheetId=SPREADSHEET_ID,
                range="'Leads'!A:AC",
                valueInputOption="RAW",
                insertDataOption="INSERT_ROWS",
                body={"values": [row]}
            )
            .execute()
        )

        updated_range = response.get(
            "updates", {}
        ).get("updatedRange", "")

        match = re.search(r"![A-Z]+(\d+):", updated_range)

        if not match:
            raise ValueError(
                f"Could not determine saved row number: {updated_range}"
            )

        row_number = int(match.group(1))

        logger.info(
            "Lead saved successfully. Lead ID: %s | Row: %s",
            lead_id,
            row_number
        )

        return {
            "lead_id": lead_id,
            "row_number": row_number
        }

    except Exception:
        logger.exception(
            "Failed to save lead to Google Sheets: %s",
            lead.email
        )
        raise


def update_email_status(
    row_number: int,
    status: str,
    gmail_message_id: str = "",
    error: str = ""
) -> None:

    allowed_statuses = {
        "Pending Send",
        "Sending",
        "Sent",
        "Failed",
        "Skipped",
        "Send Uncertain"
    }

    if status not in allowed_statuses:
        raise ValueError(f"Invalid email status: {status}")

    sent_at = (
        datetime.now(timezone.utc).isoformat()
        if status == "Sent"
        else ""
    )

    try:
        sheets_service.spreadsheets().values().batchUpdate(
            spreadsheetId=SPREADSHEET_ID,
            body={
                "valueInputOption": "RAW",
                "data": [
                    {
                        "range": f"'Leads'!Y{row_number}",
                        "values": [[status]]
                    },
                    {
                        "range": f"'Leads'!AA{row_number}:AC{row_number}",
                        "values": [[
                            gmail_message_id,
                            sent_at,
                            error
                        ]]
                    }
                ]
            }
        ).execute()

        logger.info(
            "Email status updated. Row: %s | Status: %s",
            row_number,
            status
        )

    except Exception:
        logger.exception(
            "Failed to update email status for row: %s",
            row_number
        )
        raise



def find_duplicate_lead(lead) -> dict | None:
    """
    Find an existing lead with the same email, message,
    and source to prevent duplicate processing.
    """

    try:
        response = (
            sheets_service.spreadsheets()
            .values()
            .get(
                spreadsheetId=SPREADSHEET_ID,
                range="'Leads'!A2:AC"
            )
            .execute()
        )

        rows = response.get("values", [])

        target_email = lead.email.strip().lower()
        target_message = lead.message.strip()
        target_source = (lead.source or "").strip().lower()

        for row_number, row in enumerate(rows, start=2):

            existing_email = (
                row[2].strip().lower()
                if len(row) > 2 else ""
            )

            existing_message = (
                row[5].strip()
                if len(row) > 5 else ""
            )

            existing_source = (
                row[6].strip().lower()
                if len(row) > 6 else ""
            )

            if (
                existing_email == target_email
                and existing_message == target_message
                and existing_source == target_source
            ):
                duplicate = {
                    "lead_id": row[0] if row else "",
                    "row_number": row_number,
                    "email_status": (
                        row[24] if len(row) > 24 else "Unknown"
                    )
                }

                logger.warning(
                    "Duplicate lead detected. "
                    "Existing Lead ID: %s | Row: %s",
                    duplicate["lead_id"],
                    row_number
                )

                return duplicate

        return None

    except Exception:
        logger.exception("Duplicate lead lookup failed.")
        raise



def get_recent_leads(limit: int = 100) -> list[dict]:
    """Retrieve recent lead records for the dashboard."""

    try:
        response = (
            sheets_service.spreadsheets()
            .values()
            .get(
                spreadsheetId=SPREADSHEET_ID,
                range="'Leads'!A2:AC"
            )
            .execute()
        )

        rows = response.get("values", [])

        recent_leads = []

        for row_number, row in enumerate(rows, start=2):
            row += [""] * (29 - len(row))

            recent_leads.append({
                "lead_id": row[0],
                "name": row[1],
                "email": row[2],
                "company": row[3],
                "score": row[13],
                "priority": row[14],
                "action": row[20],
                "email_status": row[24],
                "created_at": row[25],
                "row_number": row_number
            })

        return list(reversed(recent_leads[-limit:]))

    except Exception:
        logger.exception("Failed to retrieve recent leads.")
        raise


import os

from dotenv import load_dotenv

from integrations.google_sheets import sheets_service
from core.models import LeadInput
from utils.logger import get_logger


load_dotenv()

logger = get_logger(__name__)

FORM_RESPONSES_SHEET_ID = os.getenv(
    "FORM_RESPONSES_SHEET_ID"
)

FORM_WORKSHEET = "Form Responses 1"


if not FORM_RESPONSES_SHEET_ID:
    raise ValueError(
        "FORM_RESPONSES_SHEET_ID not found in .env"
    )


def get_form_submissions() -> list[dict]:
    """Retrieve Google Form submissions with their row numbers."""

    response = (
        sheets_service.spreadsheets()
        .values()
        .get(
            spreadsheetId=FORM_RESPONSES_SHEET_ID,
            range=f"'{FORM_WORKSHEET}'!A2:H"
        )
        .execute()
    )

    rows = response.get("values", [])
    submissions = []

    for row_number, row in enumerate(rows, start=2):
        try:
            row = row + [""] * (8 - len(row))

            lead = LeadInput(
                name=row[1].strip(),
                email=row[2].strip(),
                company=row[3].strip() or None,
                website=row[4].strip() or None,
                message=row[5].strip(),
                source="Google Forms",
                budget=row[6].strip() or None,
                timeline=row[7].strip() or None
            )

            submissions.append({
                "row_number": row_number,
                "lead": lead
            })

        except Exception:
            logger.exception(
                "Failed to parse Google Form row: %s",
                row_number
            )

    logger.info(
        "Retrieved %s submissions from Google Forms.",
        len(submissions)
    )

    return submissions


import re

from googleapiclient.errors import HttpError

from core.models import LeadInput
from agents.understanding_agent import understand_lead
from agents.qualification_agent import qualify_lead
from core.decision_engine import make_lead_decision
from agents.response_agent import generate_lead_response

from integrations.google_sheets import (
    save_lead_to_sheet,
    update_email_status,
    find_duplicate_lead
)

from integrations.gmail import send_email
from utils.logger import get_logger


logger = get_logger(__name__)


def is_valid_email(email: str) -> bool:
    if not email:
        return False

    pattern = r"^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+$"

    return bool(re.fullmatch(pattern, email.strip()))


def process_lead(lead: LeadInput) -> dict:
    logger.info("Starting lead processing for: %s", lead.email)

    try:
        logger.info("Running Lead Understanding Agent")
        understanding = understand_lead(lead)

        logger.info("Running Lead Qualification Agent")
        qualification = qualify_lead(lead, understanding)

        logger.info("Running Decision Engine")
        decision = make_lead_decision(qualification)

        logger.info("Running Response Generation Agent")
        generated_response = generate_lead_response(
            lead,
            understanding,
            qualification,
            decision
        )

        logger.info(
            "Lead processing completed. Score: %s | Action: %s",
            qualification.score,
            decision.action
        )

        return {
            "lead": lead,
            "understanding": understanding,
            "qualification": qualification,
            "decision": decision,
            "generated_response": generated_response
        }

    except Exception:
        logger.exception(
            "Lead processing failed for: %s",
            lead.email
        )
        raise


def process_and_send_lead(lead: LeadInput) -> dict:
    """
    Process a lead, save its analysis, and automatically
    send the generated email through Gmail.
    """

    logger.info(
        "Starting automatic lead response workflow: %s",
        lead.email
    )

    # Check for an existing identical submission first.
    duplicate = find_duplicate_lead(lead)

    if duplicate:
        logger.warning(
            "Duplicate submission blocked. Lead ID: %s | Row: %s",
            duplicate["lead_id"],
            duplicate["row_number"]
        )

        return {
            "duplicate": True,
            "lead_id": duplicate["lead_id"],
            "row_number": duplicate["row_number"],
            "email_status": duplicate["email_status"],
            "email_error": "Duplicate lead submission. Processing skipped."
        }

    # Step 1: Run all AI agents and the decision engine.
    result = process_lead(lead)

    # Step 2: Save the complete lead analysis before sending.
    sheet_record = save_lead_to_sheet(result)

    row_number = sheet_record["row_number"]
    lead_id = sheet_record["lead_id"]

    result["lead_id"] = lead_id
    result["row_number"] = row_number

    # Step 3: Skip sending if the email address is invalid.
    if not is_valid_email(lead.email):
        reason = "Missing or invalid recipient email address."

        update_email_status(
            row_number=row_number,
            status="Skipped",
            error=reason
        )

        logger.warning(
            "Email skipped for lead %s: %s",
            lead_id,
            reason
        )

        result["email_status"] = "Skipped"
        result["email_error"] = reason

        return result

    # Step 4: Mark the row as Sending before calling Gmail.
    update_email_status(
        row_number=row_number,
        status="Sending"
    )

    generated_response = result["generated_response"]

    # Step 5: Automatically send the generated email.
    try:
        gmail_message_id = send_email(
            recipient=lead.email.strip(),
            subject=generated_response.subject,
            body=generated_response.body
        )

    except Exception as error:
        logger.exception(
            "Gmail sending failed for lead %s",
            lead_id
        )

        # A permanent 4xx response (except 429) means Gmail
        # rejected the request. Other failures may be uncertain.
        if (
            isinstance(error, HttpError)
            and 400 <= error.resp.status < 500
            and error.resp.status != 429
        ):
            status = "Failed"
        else:
            status = "Send Uncertain"

        update_email_status(
            row_number=row_number,
            status=status,
            error=str(error)[:1000]
        )

        result["email_status"] = status
        result["email_error"] = str(error)

        return result

    # Step 6: Record successful Gmail acceptance.
    update_email_status(
        row_number=row_number,
        status="Sent",
        gmail_message_id=gmail_message_id
    )

    logger.info(
        "Automatic email workflow completed. "
        "Lead ID: %s | Gmail Message ID: %s",
        lead_id,
        gmail_message_id
    )

    result["email_status"] = "Sent"
    result["gmail_message_id"] = gmail_message_id

    return result

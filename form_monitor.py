
import json
import time
from pathlib import Path

from integrations.form_reader import get_form_submissions
from core.orchestrator import process_and_send_lead
from utils.logger import get_logger


logger = get_logger(__name__)

POLL_INTERVAL = 30
STATE_FILE = Path(".form_monitor_state.json")


def load_last_processed_row():
    if not STATE_FILE.exists():
        return None

    with STATE_FILE.open("r", encoding="utf-8") as file:
        state = json.load(file)

    return state.get("last_processed_row", 1)


def save_last_processed_row(row_number):
    temporary_file = STATE_FILE.with_suffix(".tmp")

    with temporary_file.open("w", encoding="utf-8") as file:
        json.dump(
            {"last_processed_row": row_number},
            file
        )

    temporary_file.replace(STATE_FILE)


def monitor_forms():
    logger.info("Google Forms monitor started.")

    last_processed_row = load_last_processed_row()

    while True:
        try:
            submissions = get_form_submissions()

            if last_processed_row is None:
                last_processed_row = max(
                    (item["row_number"] for item in submissions),
                    default=1
                )

                save_last_processed_row(last_processed_row)

                logger.info(
                    "Initial baseline set to Form Row %s.",
                    last_processed_row
                )

            new_submissions = [
                item for item in submissions
                if item["row_number"] > last_processed_row
            ]

            for submission in new_submissions:
                row_number = submission["row_number"]
                lead = submission["lead"]

                logger.info(
                    "New submission detected: Row %s | %s",
                    row_number,
                    lead.email
                )

                result = process_and_send_lead(lead)

                logger.info(
                    "Row %s processing result: %s",
                    row_number,
                    result.get("email_status")
                )

                last_processed_row = row_number
                save_last_processed_row(last_processed_row)

        except Exception:
            logger.exception("Form monitoring cycle failed.")

        logger.info("Next check in %s seconds.", POLL_INTERVAL)
        time.sleep(POLL_INTERVAL)


if __name__ == "__main__":
    try:
        monitor_forms()
    except KeyboardInterrupt:
        logger.info("Google Forms monitor stopped.")

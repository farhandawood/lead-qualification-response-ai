
from core.models import LeadQualification, LeadDecision


def make_lead_decision(
    qualification: LeadQualification
) -> LeadDecision:

    score = qualification.score

    if qualification.service_fit == "Poor":
        return LeadDecision(
            action="Disqualify",
            reason="The lead's requirements do not match our services."
        )

    if score >= 80 and qualification.intent == "High":
        return LeadDecision(
            action="Contact Immediately",
            reason="High qualification score and strong buying intent."
        )

    if score >= 60:
        return LeadDecision(
            action="Request More Information",
            reason=(
                "The lead has potential, but additional information "
                "is needed to assess commercial readiness."
            )
        )

    if score >= 40:
        return LeadDecision(
            action="Schedule Follow-up",
            reason="The lead shows moderate potential for future conversion."
        )

    return LeadDecision(
        action="Nurture",
        reason="The lead currently shows limited qualification signals."
    )

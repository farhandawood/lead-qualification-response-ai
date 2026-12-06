
from core.models import LeadQualification
from core.decision_engine import make_lead_decision


qualification = LeadQualification(
    score=75,
    priority="High",
    intent="High",
    budget_fit="Unclear",
    timeline="Unclear",
    service_fit="Good",
    reasoning="Strong business need and service alignment."
)

decision = make_lead_decision(qualification)

print("\n--- LEAD DECISION ---")
print(decision.model_dump_json(indent=2))

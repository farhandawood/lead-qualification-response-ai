
from core.models import LeadInput, LeadQualification

lead = LeadInput(
    name="John Smith",
    email="john@example.com",
    company="ABC HVAC",
    message="I need an automated system to manage incoming customer leads."
)

qualification = LeadQualification(
    score=85,
    priority="High",
    intent="High",
    budget_fit="Good",
    timeline="Immediate",
    service_fit="Good",
    reasoning="Strong interest and clear business need."
)

print("Lead:", lead.name)
print("Lead email:", lead.email)
print("Qualification score:", qualification.score)
print("Priority:", qualification.priority)
print("\nPydantic models working successfully!")

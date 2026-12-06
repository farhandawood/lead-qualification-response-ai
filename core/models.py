
from typing import Optional, Literal
from pydantic import BaseModel, Field



class LeadInput(BaseModel):
    name: str
    email: str
    company: Optional[str] = None
    website: Optional[str] = None
    message: str
    source: Optional[str] = None
    budget: Optional[str] = None
    timeline: Optional[str] = None



class LeadUnderstanding(BaseModel):
    industry: str
    business_type: str
    main_need: str
    pain_points: list[str]
    requested_service: str
    summary: str


class LeadQualification(BaseModel):
    score: int = Field(ge=0, le=100)
    priority: Literal["High", "Medium", "Low"]
    intent: Literal["High", "Medium", "Low"]
    budget_fit: Literal["Good", "Unclear", "Poor"]
    timeline: Literal["Immediate", "Short-term", "Long-term", "Unclear"]
    service_fit: Literal["Good", "Partial", "Poor"]
    reasoning: str


class LeadDecision(BaseModel):
    action: Literal[
        "Contact Immediately",
        "Schedule Follow-up",
        "Request More Information",
        "Nurture",
        "Disqualify"
    ]
    reason: str


class GeneratedResponse(BaseModel):
    subject: str
    body: str

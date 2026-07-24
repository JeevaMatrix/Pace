from pydantic import BaseModel


class ApprovalResponse(BaseModel):

    task: str

    recommended_employee: str

    confidence: int

    reasoning: list[str]

    status: str
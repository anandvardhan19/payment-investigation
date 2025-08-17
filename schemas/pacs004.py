# schemas/pacs004.py
from pydantic import BaseModel
from typing import Optional

class PACS004Return(BaseModel):
    message_id: str
    transaction_id: str
    amount: float
    currency: str
    return_reason: str
    original_message: Optional[str] = None
    status: str
    resolution: Optional[str] = None

    def enrich(self):
        self.status = "Enriched"
        return self

    def suggest_next_action(self):
        if self.status == "Enriched":
            return "Process return and notify parties"
        return "Review manually"

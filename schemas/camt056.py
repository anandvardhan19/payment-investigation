# schemas/camt056.py
from pydantic import BaseModel
from typing import Optional

class CAMT056Investigation(BaseModel):
    message_id: str
    transaction_id: str
    investigation_reason: str
    original_message: Optional[str] = None
    status: str
    resolution: Optional[str] = None

    def enrich(self):
        self.status = "Enriched"
        return self

    def suggest_next_action(self):
        if self.status == "Enriched":
            return "Request additional info from sender"
        return "Review manually"

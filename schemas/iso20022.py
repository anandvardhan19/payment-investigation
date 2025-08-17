# schemas/iso20022.py
from pydantic import BaseModel
from typing import Optional

class ISO20022PaymentInvestigation(BaseModel):
    message_id: str
    transaction_id: str
    original_message: str
    investigation_reason: str
    status: str
    resolution: Optional[str] = None

    def enrich(self):
        # Example enrichment logic
        self.status = "Enriched"
        return self

    def suggest_next_action(self):
        # Example AI suggestion logic
        if self.status == "Enriched":
            return "Request additional info from sender"
        return "Review manually"

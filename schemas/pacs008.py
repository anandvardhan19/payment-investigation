# schemas/pacs008.py
from pydantic import BaseModel
from typing import Optional

class PACS008CreditTransfer(BaseModel):
    message_id: str
    transaction_id: str
    amount: float
    currency: str
    debtor: str
    creditor: str
    remittance_information: Optional[str] = None
    status: str
    resolution: Optional[str] = None

    def enrich(self):
        self.status = "Enriched"
        return self

    def suggest_next_action(self):
        if self.status == "Enriched":
            return "Process credit transfer"
        return "Review manually"

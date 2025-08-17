# schemas/camt054.py
from pydantic import BaseModel
from typing import Optional

class CAMT054DebitCreditNotification(BaseModel):
    message_id: str
    account_id: str
    notification_date: str
    amount: float
    currency: str
    transaction_type: str
    related_transaction_id: Optional[str] = None
    status: str
    resolution: Optional[str] = None

    def enrich(self):
        self.status = "Enriched"
        return self

    def suggest_next_action(self):
        if self.status == "Enriched":
            return "Notify account holder of debit/credit"
        return "Review manually"

# schemas/camt053.py
from pydantic import BaseModel
from typing import Optional, List

class CAMT053Statement(BaseModel):
    message_id: str
    statement_date: str
    account_id: str
    opening_balance: float
    closing_balance: float
    currency: str
    transactions: Optional[List[dict]] = None
    status: str
    resolution: Optional[str] = None

    def enrich(self):
        self.status = "Enriched"
        return self

    def suggest_next_action(self):
        if self.status == "Enriched":
            return "Send statement to account holder"
        return "Review manually"

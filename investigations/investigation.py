# investigations/investigation.py
class InvestigationManager:
    def __init__(self, schemas, transactions):
        self.schemas = schemas
        self.transactions = transactions

    def enrich(self):
        # Enrich investigation data for ISO transactions
        iso_schema = self.schemas.get("ISO")
        enriched = []
        for tx in self.transactions:
            # Simulate ISO schema enrichment
            investigation = iso_schema(
                message_id=tx.get("message_id", ""),
                transaction_id=tx.get("transaction_id", ""),
                original_message=tx.get("original_message", ""),
                investigation_reason=tx.get("reason", "General Inquiry"),
                status="Received"
            )
            enriched.append(investigation.enrich())
        return enriched

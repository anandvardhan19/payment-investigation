# core/transaction.py
class TransactionCore:
    def fetch_transactions(self):
        # Integrate with core transaction system
        # Simulate ISO transaction data
        return [
            {
                "message_id": "MSG123",
                "transaction_id": "TX456",
                "original_message": "<ISO20022>...</ISO20022>",
                "reason": "Missing beneficiary info"
            },
            {
                "message_id": "MSG789",
                "transaction_id": "TX101",
                "original_message": "<ISO20022>...</ISO20022>",
                "reason": "Delayed payment"
            }
        ]

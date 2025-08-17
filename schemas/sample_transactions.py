# schemas/sample_transactions.py
sample_transactions = [
    # CAMT.053 - Statement mismatch
    {
        "type": "CAMT053Statement",
        "data": {
            "message_id": "CAMT53-002",
            "account_id": "ACC-54321",
            "statement_date": "2025-08-18",
            "opening_balance": 15000.0,
            "closing_balance": 14000.0,
            "status": "Received"
        },
        "purpose": "Statement mismatch investigation"
    },
    # CAMT.054 - Unexpected debit
    {
        "type": "CAMT054DebitCreditNotification",
        "data": {
            "message_id": "CAMT54-002",
            "account_id": "ACC-67891",
            "notification_date": "2025-08-18",
            "amount": 200.0,
            "transaction_type": "Debit",
            "status": "Received"
        },
        "purpose": "Unexpected debit investigation"
    },
    # CAMT.056 - Payment recall
    {
        "type": "CAMT056Investigation",
        "data": {
            "message_id": "CAMT56-002",
            "transaction_id": "TX-CAMT56-124",
            "investigation_reason": "Payment recall requested",
            "status": "Received"
        },
        "purpose": "Payment recall investigation"
    },
    # PACS.008 - Large transfer flagged
    {
        "type": "PACS008CreditTransfer",
        "data": {
            "message_id": "PACS008-002",
            "transaction_id": "TX-PACS008-457",
            "amount": 100000.0,
            "currency": "EUR",
            "debtor": "Alice Corp",
            "creditor": "Bob Ltd",
            "status": "Received"
        },
        "purpose": "Large transfer flagged for review"
    },
    # PACS.004 - Return due to compliance
    {
        "type": "PACS004Return",
        "data": {
            "message_id": "PACS004-002",
            "transaction_id": "TX-PACS004-790",
            "amount": 5000.0,
            "currency": "GBP",
            "return_reason": "Compliance issue",
            "status": "Received"
        },
        "purpose": "Return due to compliance investigation"
    }
]

# tests/test_iso20022_camt56.py
from schemas.iso20022 import ISO20022PaymentInvestigation

def test_camt56_investigation():
    camt56_sample = {
        "message_id": "CAMT56-001",
        "transaction_id": "TX-CAMT56-123",
        "original_message": "<Document><FIToFIPmtStsRpt>...</FIToFIPmtStsRpt></Document>",
        "investigation_reason": "Payment status unclear",
        "status": "Received"
    }
    investigation = ISO20022PaymentInvestigation(**camt56_sample)
    enriched = investigation.enrich()
    action = enriched.suggest_next_action()
    print(f"Enriched Status: {enriched.status}")
    print(f"Next Best Action: {action}")

if __name__ == "__main__":
    test_camt56_investigation()

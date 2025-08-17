# schemas/loader.py
class SchemaLoader:
    def load_all(self):
        # Load SWIFT, ISO, and other schemas
        from schemas.iso20022 import ISO20022PaymentInvestigation
        from schemas.camt053 import CAMT053Statement
        from schemas.camt054 import CAMT054DebitCreditNotification
        from schemas.camt056 import CAMT056Investigation
        from schemas.pacs008 import PACS008CreditTransfer
        from schemas.pacs004 import PACS004Return
        return {
            "SWIFT": {},
            "ISO20022PaymentInvestigation": ISO20022PaymentInvestigation,
            "CAMT053Statement": CAMT053Statement,
            "CAMT054DebitCreditNotification": CAMT054DebitCreditNotification,
            "CAMT056Investigation": CAMT056Investigation,
            "PACS008CreditTransfer": PACS008CreditTransfer,
            "PACS004Return": PACS004Return
        }

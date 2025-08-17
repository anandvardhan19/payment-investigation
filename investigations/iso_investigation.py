# investigations/iso_investigation.py
from schemas.camt053 import CAMT053Statement
from schemas.camt054 import CAMT054DebitCreditNotification
from schemas.camt056 import CAMT056Investigation
from schemas.pacs008 import PACS008CreditTransfer
from schemas.pacs004 import PACS004Return

class ISOInvestigationProcess:
    @staticmethod
    def process_camt053(data):
        investigation = CAMT053Statement(**data)
        enriched = investigation.enrich()
        action = enriched.suggest_next_action()
        return enriched, action

    @staticmethod
    def process_camt054(data):
        investigation = CAMT054DebitCreditNotification(**data)
        enriched = investigation.enrich()
        action = enriched.suggest_next_action()
        return enriched, action

    @staticmethod
    def process_camt056(data):
        investigation = CAMT056Investigation(**data)
        enriched = investigation.enrich()
        action = enriched.suggest_next_action()
        return enriched, action

    @staticmethod
    def process_pacs008(data):
        investigation = PACS008CreditTransfer(**data)
        enriched = investigation.enrich()
        action = enriched.suggest_next_action()
        return enriched, action

    @staticmethod
    def process_pacs004(data):
        investigation = PACS004Return(**data)
        enriched = investigation.enrich()
        action = enriched.suggest_next_action()
        return enriched, action

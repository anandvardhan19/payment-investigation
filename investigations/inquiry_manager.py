# investigations/inquiry_manager.py
from investigations.iso_investigation import ISOInvestigationProcess

class Inquiry:
    def __init__(self, inquiry_type, data, purpose):
        self.inquiry_type = inquiry_type
        self.data = data
        self.purpose = purpose
        self.status = "Created"
        self.enriched = None
        self.action = None
        self.closed = False

    def process(self):
        method_map = {
            "CAMT053Statement": ISOInvestigationProcess.process_camt053,
            "CAMT054DebitCreditNotification": ISOInvestigationProcess.process_camt054,
            "CAMT056Investigation": ISOInvestigationProcess.process_camt056,
            "PACS008CreditTransfer": ISOInvestigationProcess.process_pacs008,
            "PACS004Return": ISOInvestigationProcess.process_pacs004
        }
        process_func = method_map[self.inquiry_type]
        self.enriched, self.action = process_func(self.data)
        self.status = "Processed"

    def close(self):
        self.closed = True
        self.status = "Closed"

class InquiryManager:
    def __init__(self):
        self.inquiries = []

    def create_inquiry(self, inquiry_type, data, purpose):
        inquiry = Inquiry(inquiry_type, data, purpose)
        self.inquiries.append(inquiry)
        return inquiry

    def process_all(self):
        for inquiry in self.inquiries:
            if inquiry.status == "Created":
                inquiry.process()

    def close_inquiry(self, idx):
        if 0 <= idx < len(self.inquiries):
            self.inquiries[idx].close()

    def view_inquiries(self):
        view = []
        for idx, inquiry in enumerate(self.inquiries):
            view.append({
                "id": idx,
                "type": inquiry.inquiry_type,
                "purpose": inquiry.purpose,
                "status": inquiry.status,
                "action": inquiry.action,
                "closed": inquiry.closed
            })
        return view

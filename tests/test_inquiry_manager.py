# tests/test_inquiry_manager.py
from investigations.inquiry_manager import InquiryManager
from schemas.sample_transactions import sample_transactions


def test_inquiry_manager():
    manager = InquiryManager()
    # Create inquiries from sample transactions
    for tx in sample_transactions:
        manager.create_inquiry(tx["type"], tx["data"], tx["purpose"])
    # Process all inquiries
    manager.process_all()
    # View all inquiries
    view = manager.view_inquiries()
    print("All Inquiries:")
    for inquiry in view:
        print(inquiry)
    # Close the first inquiry
    manager.close_inquiry(0)
    print("\nAfter closing first inquiry:")
    for inquiry in manager.view_inquiries():
        print(inquiry)

if __name__ == "__main__":
    test_inquiry_manager()

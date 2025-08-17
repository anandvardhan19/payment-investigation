# investigations/inquiry_prompt.py
from investigations.iso_investigation import ISOInvestigationProcess

inquiry_types = {
    "CAMT053Statement": [
        "message_id", "account_id", "statement_date", "opening_balance", "closing_balance", "status"
    ],
    "CAMT054DebitCreditNotification": [
        "message_id", "account_id", "notification_date", "amount", "transaction_type", "status"
    ],
    "CAMT056Investigation": [
        "message_id", "transaction_id", "investigation_reason", "status"
    ],
    "PACS008CreditTransfer": [
        "message_id", "transaction_id", "amount", "currency", "debtor", "creditor", "status"
    ],
    "PACS004Return": [
        "message_id", "transaction_id", "amount", "currency", "return_reason", "status"
    ]
}

def prompt_for_inquiry():
    print("Select inquiry type:")
    for idx, key in enumerate(inquiry_types.keys(), 1):
        print(f"{idx}. {key}")
    choice = int(input("Enter choice number: "))
    inquiry_key = list(inquiry_types.keys())[choice - 1]
    fields = inquiry_types[inquiry_key]
    data = {}
    print(f"Enter data for {inquiry_key}:")
    for field in fields:
        value = input(f"  {field}: ")
        # Convert numeric fields
        if field in ["opening_balance", "closing_balance", "amount"]:
            value = float(value)
        data[field] = value
    # Trigger investigation
    # Map inquiry type to correct method name
    method_map = {
        "CAMT053Statement": "process_camt053",
        "CAMT054DebitCreditNotification": "process_camt054",
        "CAMT056Investigation": "process_camt056",
        "PACS008CreditTransfer": "process_pacs008",
        "PACS004Return": "process_pacs004"
    }
    method_name = method_map[inquiry_key]
    process_func = getattr(ISOInvestigationProcess, method_name)
    enriched, action = process_func(data)
    print(f"\nInvestigation Result:")
    print(f"  Enriched Status: {enriched.status}")
    print(f"  Next Best Action: {action}")

if __name__ == "__main__":
    prompt_for_inquiry()

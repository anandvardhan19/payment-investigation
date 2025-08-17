import datetime
from investigations.inquiry_manager import InquiryManager

def prompt_user():
    print("=== Payment Investigation Mobile Simulator ===")
    valid_types = [
        "CAMT053Statement",
        "CAMT054DebitCreditNotification",
        "CAMT056Investigation",
        "PACS008CreditTransfer",
        "PACS004Return"
    ]
    required_fields = {
        "CAMT053Statement": ["message_id", "transaction_id", "original_message", "status"],
        "CAMT054DebitCreditNotification": ["message_id", "transaction_id", "original_message", "status"],
        "CAMT056Investigation": ["message_id", "transaction_id", "investigation_reason", "status"],
        "PACS008CreditTransfer": ["message_id", "transaction_id", "original_message", "status"],
        "PACS004Return": ["message_id", "transaction_id", "original_message", "status"]
    }
    print("Select investigation type:")
    for idx, t in enumerate(valid_types, 1):
        print(f"  {idx}. {t}")
    while True:
        try:
            choice = int(input(f"Enter choice (1-{len(valid_types)}): "))
            if 1 <= choice <= len(valid_types):
                investigation_type = valid_types[choice - 1]
                break
            else:
                print("Invalid choice. Try again.")
        except ValueError:
            print("Please enter a number.")
    print(f"Enter details for {investigation_type}:")
    import uuid, random, datetime as dt
    data = {}
    predefined_statuses = [
        "Received",
        "In Progress",
        "Awaiting Information",
        "Completed",
        "Rejected",
        "Cancelled"
    ]
    # Default test data
    auto_defaults = {
        "message_id": lambda: f"MSG-{uuid.uuid4().hex[:8]}",
        "transaction_id": lambda: f"TRN-{uuid.uuid4().hex[:8]}",
        "original_message": lambda: f"Sample message {random.randint(1000,9999)}",
        "investigation_reason": lambda: random.choice(["Payment delay", "Missing funds", "Duplicate transaction", "Cancel payment"]),
        "status": lambda: random.choice(predefined_statuses)
    }
    for field in required_fields[investigation_type]:
        default_val = auto_defaults[field]() if field in auto_defaults else ""
        if field == "status":
            print("  status options:")
            for idx, s in enumerate(predefined_statuses, 1):
                print(f"    {idx}. {s}")
            print(f"  [Default: {default_val}]")
            inp = input(f"  Select status (1-{len(predefined_statuses)}) or press Enter for default: ")
            if inp.strip() == "":
                value = default_val
            else:
                try:
                    choice = int(inp)
                    if 1 <= choice <= len(predefined_statuses):
                        value = predefined_statuses[choice - 1]
                    else:
                        print("  Invalid choice. Using default.")
                        value = default_val
                except ValueError:
                    print("  Invalid input. Using default.")
                    value = default_val
        else:
            print(f"  [Default: {default_val}]")
            inp = input(f"  {field}: ")
            value = inp if inp.strip() else default_val
        data[field] = value
    # Add reason for all types for compatibility
    reason_default = random.choice(["Payment investigation", "Compliance check", "Customer request"])
    inp = input(f"Enter reason for investigation [Default: {reason_default}]: ")
    data["reason"] = inp if inp.strip() else reason_default
    return {
        "type": investigation_type,
        "data": data,
        "reason": data["reason"]
    }

def main():
    user_input = prompt_user()
    # Validate date if present
    if "transaction_date" in user_input["data"]:
        try:
            datetime.datetime.strptime(user_input["data"]["transaction_date"], "%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD.")
            return
    inquiry_type = user_input["type"]
    purpose = user_input["reason"]
    data = user_input["data"]
    manager = InquiryManager()
    inquiry = manager.create_inquiry(inquiry_type, data, purpose)
    inquiry.process()
    print("\n=== Investigation Outcome ===")
    print(f"Status: {inquiry.status}")
    print(f"Enriched Data: {inquiry.enriched}")
    print(f"Suggested Action: {inquiry.action}")
    print(f"Closed: {inquiry.closed}")

if __name__ == "__main__":
    main()

"""
main.py - Entry point for Payment Investigation System
"""
from core.transaction import TransactionCore
from investigations.investigation import InvestigationManager
from notifications.notifier import Notifier
from ai.suggester import NextBestActionSuggester
from schemas.loader import SchemaLoader


def main():
    # Load schemas (SWIFT, ISO, etc.)
    schema_loader = SchemaLoader()
    schemas = schema_loader.load_all()

    # Integrate with core transaction system
    transaction_core = TransactionCore()
    transactions = transaction_core.fetch_transactions()

    # Start investigation process
    investigation_manager = InvestigationManager(schemas, transactions)
    enriched_data = investigation_manager.enrich()

    # AI suggestion for next best action
    suggester = NextBestActionSuggester()
    next_action = suggester.suggest(enriched_data)

    # Notify stakeholders
    notifier = Notifier()
    notifier.notify_all(next_action)

    print("Investigation process completed.")

if __name__ == "__main__":
    main()

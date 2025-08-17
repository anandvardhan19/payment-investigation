# ai/suggester.py
class NextBestActionSuggester:
    def suggest(self, enriched_data):
        # Use AI to suggest next best action for ISO investigations
        actions = []
        for investigation in enriched_data:
            actions.append(investigation.suggest_next_action())
        return actions

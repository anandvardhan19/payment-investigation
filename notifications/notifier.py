# notifications/notifier.py
class Notifier:
    def notify_all(self, actions):
        # Send email, SMS, and notifications for each action
        for idx, action in enumerate(actions):
            print(f"Notifying stakeholders for case {idx+1}: {action}")

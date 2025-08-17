# Payment Investigations Module

## Overview
This project is a modular payment investigation system designed to:
- Receive/respond to SWIFT and ISO message formats
- Integrate with core transaction systems
- Enrich investigation data
- Use AI to suggest next best actions
- Support email, SMS, and notification interactions
- Include all major industry message schemas

## Structure
- `/schemas`: SWIFT, ISO, and other message schemas
- `/core`: Integration with transaction systems
- `/ai`: AI logic for next best action
- `/notifications`: Email, SMS, and notification logic
- `/investigations`: Main investigation process

## Getting Started
1. Install dependencies: `pip install -r requirements.txt`
2. Run the main module: `python main.py`

## Extending
- Add new schemas to `/schemas`
- Integrate new notification channels in `/notifications`
- Enhance AI logic in `/ai`

## Contact
For questions, contact the project maintainer.

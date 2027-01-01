# Perspective Drawing — Interactive Educational Automation

An open-source Python toolkit and Firebase web-room engine designed for running automated, multi-day interactive courses that teach students perspective drawing.

## Key Features
- **Automated Lesson Delivery:** Scheduled content broadcasts and daily course progression (`daily_broadcast.py`, `run_schedule.py`).
- **Multi-Actor Chat Engine:** Interactive conversational scripts (`actors.py`, `director.py`, `auto_chat.py`, `web_chat_actors.py`) that simulate a live group learning environment and guide students through assignments.
- **Firebase Integration:** Dynamic web room creation, real-time database rules, and state management (`create_web_room.py`, `clear_firebase.py`).
- **Session & Profile Management:** Tools for account initialization, profile setup, and automated cleanup (`login_accounts.py`, `setup_profiles.py`, `cleanup.py`).

## Project Structure
- `actors.py` / `director.py` / `auto_chat.py` — Core logic for automated chat interactions and lesson pacing.
- `texts.py` / `texts_day1.py`–`texts_day4.py` — Structured educational content and daily drawing prompts.
- `create_web_room.py` / `firebase-database.rules.json` — Web room deployment and Firebase configuration.
- `run_schedule.py` / `daily_broadcast.py` — Automation scheduler for multi-day marathons.

## Setup & Usage
1. Clone the repository:
   ```bash
   git clone https://github.com
   cd perspective_drawing
```

1. Install required Python dependencies (e.g., `firebase-admin`, Telegram client libraries).
2. Configure your local environment variables for Telegram API credentials and Firebase access.
3. Initialize sessions via `login_accounts.py` and launch the course scheduler with `run_schedule.py`.

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.


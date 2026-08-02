# Instagram Bot

A modular, production-ready Instagram bot using Python 3.11 and [instagrapi](https://github.com/adw0rd/instagrapi).

## Features

- Secure login via `.env`
- Fetch followers & following
- Auto-like and auto-comment on posts by hashtag or user
- Optional: Send DMs
- Modular, reusable code with logging and error handling

## Setup

1. **Clone the repo**
2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
3. **Configure your credentials**
   - Copy `.env.example` to `.env` and fill in your Instagram username and password.

4. **Run the bot**
   ```bash
   python main.py
   ```

## Notes

- Use a test account to avoid bans.
- All actions have random delays to mimic human behavior.
- Extend `actions.py` for more features.

## env style
USERNAME:username
PASSWORD :password

## License

MIT

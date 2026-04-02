# 📱 Telegram Contact Linker Bot

A robust, lightweight, and elegant Telegram bot developed in Python. This bot is specifically designed to request, sanitize, and securely store users' contact information (mapping their phone number to their Telegram `chat_id`) into a Redis database. It lays the foundational work for robust notification systems.

---

## 🌟 Key Features

- **Seamless Contact Sharing:** Utilizes Telegram's native `request_contact=True` button for a secure and frictionless user experience.
- **Persistent Data Storage:** Integrates with a local Redis instances to indefinitely store user mappings (`telegram:user:{phone} -> chat_id`).
- **Environment Variable Security:** Implements `python-dotenv` to isolate and secure sensitive credentials like the Telegram API token.
- **Persistent UI Interaction:** Ensures the contact-sharing keyboard remains active and accessible to users after interactions.

## 🛠️ Technology Stack

- **[Python](https://www.python.org/)** - Core programming language.
- **[pyTelegramBotAPI](https://github.com/eternnoir/pyTelegramBotAPI)** - A simple, but extensible Python implementation for the Telegram Bot API.
- **[Redis](https://redis.io/)** - High-performance in-memory data store for state management.
- **[python-dotenv](https://saurabh-kumar.com/python-dotenv/)** - Environment variable management tool.

---

## 🚀 Setup & Installation

### 1. Prerequisites

Ensure you have the following installed on your system:
- `python3` (v3.10 or newer recommended)
- `pip` (Python package manager)
- A running **Redis** server on your local machine (listening on the default port `6379`).

### 2. Clone or Enter the Project Directory

Navigate to the project directory where the bot source code resides.

### 3. Create a Virtual Environment

It is good practice to isolate your project dependencies:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

Install the required Python packages using the provided `requirements.txt` file:

```bash
pip install -r requirements.txt
```

### 5. Setup Environment Variables

Create a file named `.env` in the root of your project directory and add your unique Telegram Bot Token:

```env
TELEGRAM_BOT_TOKEN=your_token_here
```

### 6. Run the Bot

Launch the bot and start its infinity polling mechanism:

```bash
python index.py
```

---

## 🔍 How It Works

1. **Initialization (`/start`)**: Upon a user initiating interaction via the `/start` command, the bot deploys an interactive keyboard with a native "Share my number" button.
2. **Contact Submission**: When the user taps the button, Telegram securely forwards their contact details to the bot.
3. **Data Sanitization & Storage**: The bot cleans the incoming phone number (stripping symbols and spaces) and persists the mapping `telegram:user:{clean_phone}` to the user's unique `chat_id` inside the Redis database with no expiration natively set.
4. **Confirmation**: The user immediately receives an "Account Linked!" confirmation message.

---

*Developed for integration and scalability with notification systems via Telegram.*

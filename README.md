# 🤖 Mobina Quiz Bot

A simple and interactive Telegram Quiz Bot built with **Python** and the **python-telegram-bot** library.

The bot allows users to start a quiz, answer multiple-choice questions using interactive buttons, receive instant feedback, and see their final score.

## ✨ Features

* 🎯 Interactive quiz
* 📝 Multiple-choice questions
* 🔘 Inline keyboard buttons
* ✅ Instant answer validation
* 📊 Automatic score calculation
* 📈 Final percentage
* 🔄 Restart quiz
* 📚 `/help` command
* ⚠️ Basic error handling
* 🔐 Secure token management using environment variables

## 🛠️ Technologies

* Python 3
* python-telegram-bot
* Telegram Bot API
* Async/Await

## 📁 Project Structure

```text

mobina-quiz-bot/

│

├── bot.py

├── requirements.txt

├── .gitignore

└── README.md

```

## ⚙️ Installation

### 1. Clone the repository

```bash

git clone https://github.com/YOUR\_USERNAME/mobina-quiz-bot.git

cd mobina-quiz-bot

```

### 2. Install dependencies

```bash

pip install -r requirements.txt

```

### 3. Set the Bot Token

The Telegram Bot Token should never be stored directly in the source code.

#### Windows PowerShell

```powershell

$env:BOT\_TOKEN="YOUR\_BOT\_TOKEN"

```

#### Linux / macOS

```bash

export BOT\_TOKEN="YOUR\_BOT\_TOKEN"

```

### 4. Run the bot

```bash

python bot.py

```

## 🎮 How It Works

The user starts the bot with:

```text

/start

```

The bot displays a welcome message and a button to start the quiz.

The quiz then follows this flow:

```text

Start

&#x20; ↓

Question

&#x20; ↓

Multiple-choice buttons

&#x20; ↓

Answer validation

&#x20; ↓

Score update

&#x20; ↓

Next question

&#x20; ↓

Final result

```

At the end of the quiz, the bot displays:

* Correct answers
* Total questions
* Percentage
* Performance message
* Restart button

## 🧠 Python Concepts

This project demonstrates practical use of:

* Functions
* Lists and dictionaries
* Loops
* Conditional statements
* Exception handling
* Environment variables
* Async/Await
* Event handlers
* Callback queries
* Inline keyboards

## 🔐 Security

The Bot Token should be loaded using an environment variable:

```python

TOKEN = os.getenv("BOT\_TOKEN")

```

Never upload a real Bot Token to a public GitHub repository.

## 🚀 Future Improvements

Possible future versions could include:

* 🗄️ SQLite database
* 👤 User profiles
* 🏆 Leaderboard
* 📊 User statistics
* ➕ Admin panel
* 🧩 Quiz categories
* ⏱️ Question time limits
* 🌐 FastAPI backend
* ☁️ Cloud deployment

## 📌 Project Status

**Version:** 1.0

This is a learning project focused on Python, asynchronous programming, and Telegram Bot development.

## 👩‍💻 Author

**Mobina**

Python Learning Project — Telegram Bot Development
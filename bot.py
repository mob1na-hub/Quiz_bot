import logging
import os

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

# =========================
# TOKEN
# =========================

TOKEN = "your.token"


# =========================
# LOGGING
# =========================

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

logger = logging.getLogger(__name__)


# =========================
# QUESTIONS
# =========================

QUESTIONS = [
    {
        "question": "کدام زبان برای Backend مناسب است؟",
        "options": [
            "Python",
            "HTML",
            "CSS",
            "Photoshop",
        ],
        "answer": 0,
    },
    {
        "question": "کدام مورد یک Data Type در Python است؟",
        "options": [
            "list",
            "button",
            "website",
            "server",
        ],
        "answer": 0,
    },
    {
        "question": "برای تعریف تابع در Python از چه کلمه‌ای استفاده می‌کنیم؟",
        "options": [
            "function",
            "def",
            "func",
            "define",
        ],
        "answer": 1,
    },
    {
        "question": "SQLite چیست؟",
        "options": [
            "یک Database",
            "یک زبان برنامه‌نویسی",
            "یک سیستم‌عامل",
            "یک مرورگر",
        ],
        "answer": 0,
    },
    {
        "question": "FastAPI برای چه کاری استفاده می‌شود؟",
        "options": [
            "ساخت API",
            "ویرایش عکس",
            "ساخت موسیقی",
            "طراحی لوگو",
        ],
        "answer": 0,
    },
]


# =========================
# START
# =========================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    context.user_data["score"] = 0
    context.user_data["question"] = 0

    keyboard = [
        [
            InlineKeyboardButton(
                "🎯 شروع آزمون",
                callback_data="start_quiz"
            )
        ]
    ]

    await update.message.reply_text(
        "سلام! 👋\n\n"
        "به Quiz Bot خوش اومدی.\n"
        f"این آزمون {len(QUESTIONS)} سؤال داره.\n\n"
        "آماده‌ای؟ 😎",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


# =========================
# SEND QUESTION
# =========================

async def send_question(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    question_number = context.user_data.get(
        "question",
        0
    )

    # پایان آزمون
    if question_number >= len(QUESTIONS):
        await finish_quiz(update, context)
        return

    question = QUESTIONS[question_number]

    keyboard = []

    for index, option in enumerate(question["options"]):

        keyboard.append(
            [
                InlineKeyboardButton(
                    option,
                    callback_data=f"answer:{index}",
                )
            ]
        )

    keyboard.append(
        [
            InlineKeyboardButton(
                f"❓ سؤال {question_number + 1}/{len(QUESTIONS)}",
                callback_data="nothing",
            )
        ]
    )

    text = (
        f"📝 سؤال {question_number + 1} از {len(QUESTIONS)}\n\n"
        f"{question['question']}"
    )

    if update.callback_query:

        await update.callback_query.edit_message_text(
            text,
            reply_markup=InlineKeyboardMarkup(keyboard),
        )

    else:

        await update.message.reply_text(
            text,
            reply_markup=InlineKeyboardMarkup(keyboard),
        )


# =========================
# BUTTON HANDLER
# =========================

async def button_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    query = update.callback_query

    await query.answer()

    data = query.data

    # شروع آزمون
    if data == "start_quiz":

        context.user_data["score"] = 0
        context.user_data["question"] = 0

        await send_question(
            update,
            context
        )

        return

    # دکمه شماره سوال
    if data == "nothing":
        return

    # پاسخ سوال
    if data.startswith("answer:"):

        try:
            selected_answer = int(
                data.split(":")[1]
            )

        except (ValueError, IndexError):

            await query.edit_message_text(
                "❌ پاسخ نامعتبر است.\n\n"
                "لطفاً دوباره /start را بزن."
            )

            return

        question_number = context.user_data.get(
            "question",
            0
        )

        if question_number >= len(QUESTIONS):

            await finish_quiz(
                update,
                context
            )

            return

        question = QUESTIONS[question_number]

        # بررسی جواب
        if selected_answer == question["answer"]:

            context.user_data["score"] = (
                context.user_data.get("score", 0) + 1
            )

            result = "✅ درست!"

        else:

            correct_answer = question["options"][
                question["answer"]
            ]

            result = (
                "❌ اشتباه!\n\n"
                f"پاسخ درست: {correct_answer}"
            )

        # سوال بعد
        context.user_data["question"] = (
            question_number + 1
        )

        await query.edit_message_text(
            result
        )

        # نمایش سوال بعدی
        await send_question(
            update,
            context
        )


# =========================
# FINISH QUIZ
# =========================

async def finish_quiz(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    score = context.user_data.get(
        "score",
        0
    )

    total = len(QUESTIONS)

    percentage = round(
        (score / total) * 100
    )

    if percentage >= 80:

        message = "🏆 عالی بود!"

    elif percentage >= 50:

        message = "👏 خوب بود!"

    else:

        message = "💪 دوباره امتحان کن!"

    keyboard = [
        [
            InlineKeyboardButton(
                "🔄 آزمون دوباره",
                callback_data="start_quiz",
            )
        ]
    ]

    text = (
        "🎉 آزمون تمام شد!\n\n"
        f"📊 امتیاز: {score}/{total}\n"
        f"📈 درصد: {percentage}%\n\n"
        f"{message}"
    )

    if update.callback_query:

        await update.callback_query.edit_message_text(
            text,
            reply_markup=InlineKeyboardMarkup(keyboard),
        )

    else:

        await update.message.reply_text(
            text,
            reply_markup=InlineKeyboardMarkup(keyboard),
        )


# =========================
# HELP
# =========================

async def help_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    await update.message.reply_text(
        "📚 راهنمای Quiz Bot\n\n"
        "/start - شروع آزمون\n"
        "/help - نمایش راهنما\n\n"
        "با انتخاب هر گزینه، پاسخ شما بررسی می‌شود."
    )


# =========================
# ERROR HANDLER
# =========================

async def error_handler(
    update: object,
    context: ContextTypes.DEFAULT_TYPE
):

    logger.error(
        "Exception while handling an update:",
        exc_info=context.error,
    )


# =========================
# MAIN
# =========================

def main():

    if TOKEN == "YOUR_BOT_TOKEN_HERE":

        raise ValueError(
            "❌ توکن بات تنظیم نشده است."
        )

    application = (
        Application
        .builder()
        .token(TOKEN)
        .build()
    )

    application.add_handler(
        CommandHandler(
            "start",
            start
        )
    )

    application.add_handler(
        CommandHandler(
            "help",
            help_command
        )
    )

    application.add_handler(
        CallbackQueryHandler(
            button_handler
        )
    )

    application.add_error_handler(
        error_handler
    )

    print("🤖 Bot is running...")

    application.run_polling()


# =========================
# RUN
# =========================

if __name__ == "__main__":
    main()
from telegram import ReplyKeyboardMarkup, KeyboardButton
from bot_config import LANGUAGES, logger
import os
import glob
from datetime import datetime, timedelta

def get_main_menu_keyboard(lang: str):
    buttons = [
        [KeyboardButton(LANGUAGES[lang]['ask_btn'])],
        [KeyboardButton(LANGUAGES[lang]['admission_btn']), KeyboardButton(LANGUAGES[lang]['programs_btn'])],
        [KeyboardButton(LANGUAGES[lang]['fees_btn']), KeyboardButton(LANGUAGES[lang]['scholarships_btn'])],
        [KeyboardButton(LANGUAGES[lang]['dorm_btn']), KeyboardButton(LANGUAGES[lang]['international_btn'])],
        [KeyboardButton(LANGUAGES[lang]['contacts_btn'])],
        [KeyboardButton(LANGUAGES[lang]['lang_btn'])]
    ]
    return ReplyKeyboardMarkup(buttons, resize_keyboard=True)

def get_lang_menu_keyboard():
    return ReplyKeyboardMarkup([
        [KeyboardButton("English 🇬🇧"), KeyboardButton("Русский 🇷🇺"), KeyboardButton("Қазақша 🇰🇿")]
    ], resize_keyboard=True)

def get_cancel_keyboard(lang: str):
    return ReplyKeyboardMarkup(
        [[KeyboardButton(LANGUAGES[lang]['cancel'])]], 
        resize_keyboard=True
    )

def cleanup_temp_files(max_age_hours=1):
    """Remove temporary files older than specified time"""
    try:
        current_time = datetime.now()
        for file_path in glob.glob("temp_*.*"):
            file_time = datetime.fromtimestamp(os.path.getctime(file_path))
            if current_time - file_time > timedelta(hours=max_age_hours):
                os.remove(file_path)
                logger.info(f"Removed temp file: {file_path}")
    except Exception as e:
        logger.error(f"Cleanup error: {str(e)}")

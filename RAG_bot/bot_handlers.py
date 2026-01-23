from telegram import Update
from telegram.ext import ContextTypes
from asyncio import to_thread

from bot_utils import (
    get_main_menu_keyboard,
    get_lang_menu_keyboard,
    get_cancel_keyboard
)
from bot_config import (
    LANGUAGES,
    TOPIC_QUESTIONS,
    TOPIC_HINTS,
    DEFAULT_LANG,
    MAIN_MENU,
    ASK_QUESTION,
    CHANGE_LANG,
    logger
)
from Requests import answer

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['lang'] = DEFAULT_LANG
    lang = context.user_data['lang']

    await update.message.reply_text(
        text=LANGUAGES[lang]['welcome'],
        reply_markup=get_main_menu_keyboard(lang)
    )
    return MAIN_MENU

async def main_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lang = context.user_data.get('lang', DEFAULT_LANG)
    text = update.message.text

    if text == LANGUAGES[lang]['ask_btn']:
        await update.message.reply_text(
            LANGUAGES[lang]['ask_prompt'],
            reply_markup=get_cancel_keyboard(lang)
        )
        return ASK_QUESTION

    if text == LANGUAGES[lang]['lang_btn']:
        await update.message.reply_text(
            LANGUAGES[lang]['select_lang'],
            reply_markup=get_lang_menu_keyboard()
        )
        return CHANGE_LANG

    topic_map = {
        LANGUAGES[lang]['admission_btn']: 'admission',
        LANGUAGES[lang]['programs_btn']: 'programs',
        LANGUAGES[lang]['fees_btn']: 'fees',
        LANGUAGES[lang]['scholarships_btn']: 'scholarships',
        LANGUAGES[lang]['dorm_btn']: 'dorm',
        LANGUAGES[lang]['international_btn']: 'international',
        LANGUAGES[lang]['contacts_btn']: 'contacts'
    }

    if text in topic_map:
        return await handle_topic(update, context, topic_map[text])

    await update.message.reply_text(
        LANGUAGES[lang]['invalid_input'],
        reply_markup=get_main_menu_keyboard(lang)
    )
    return MAIN_MENU

async def handle_topic(update: Update, context: ContextTypes.DEFAULT_TYPE, topic_key: str):
    lang = context.user_data.get('lang', DEFAULT_LANG)
    prompt_map = TOPIC_QUESTIONS.get(lang, TOPIC_QUESTIONS.get('en', {}))
    prompt = prompt_map.get(topic_key)
    hint_map = TOPIC_HINTS.get(lang, TOPIC_HINTS.get('en', {}))
    hint = hint_map.get(topic_key)

    if not prompt:
        await update.message.reply_text(
            LANGUAGES[lang]['invalid_input'],
            reply_markup=get_main_menu_keyboard(lang)
        )
        return MAIN_MENU

    if hint:
        await update.message.reply_text(hint)

    await update.message.reply_text(LANGUAGES[lang]['processing'])

    try:
        response = await to_thread(answer, prompt, lang, topic_key)
        await update.message.reply_text(response)
    except Exception as exc:
        logger.error(f"Topic handler error: {exc}")
        await update.message.reply_text(
            f"❌ {LANGUAGES[lang]['error']}: {str(exc)}",
            reply_markup=get_main_menu_keyboard(lang)
        )
        return MAIN_MENU

    await update.message.reply_text(
        LANGUAGES[lang]['after_answer'],
        reply_markup=get_main_menu_keyboard(lang)
    )
    return MAIN_MENU

async def handle_question(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lang = context.user_data.get('lang', DEFAULT_LANG)
    text = update.message.text

    if text == LANGUAGES[lang]['cancel']:
        await update.message.reply_text(
            LANGUAGES[lang]['canceled'],
            reply_markup=get_main_menu_keyboard(lang)
        )
        return MAIN_MENU

    await update.message.reply_text(LANGUAGES[lang]['processing'])

    try:
        response = await to_thread(answer, text, lang, None)
        await update.message.reply_text(response)
    except Exception as exc:
        logger.error(f"Question handler error: {exc}")
        await update.message.reply_text(
            f"❌ {LANGUAGES[lang]['error']}: {str(exc)}",
            reply_markup=get_main_menu_keyboard(lang)
        )
        return MAIN_MENU

    await update.message.reply_text(
        LANGUAGES[lang]['after_answer'],
        reply_markup=get_main_menu_keyboard(lang)
    )
    return MAIN_MENU

async def handle_language(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lang_map = {
        "English 🇬🇧": 'en',
        "Русский 🇷🇺": 'ru',
        "Қазақша 🇰🇿": 'kk'
    }
    text = update.message.text

    if text in lang_map:
        lang = lang_map[text]
        context.user_data['lang'] = lang
        await update.message.reply_text(
            LANGUAGES[lang]['lang_changed'],
            reply_markup=get_main_menu_keyboard(lang)
        )
    else:
        current_lang = context.user_data.get('lang', DEFAULT_LANG)
        await update.message.reply_text(
            LANGUAGES[current_lang]['select_lang'],
            reply_markup=get_lang_menu_keyboard()
        )

    return MAIN_MENU

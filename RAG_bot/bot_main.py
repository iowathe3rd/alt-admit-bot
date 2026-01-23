import os
from telegram.ext import (
    ApplicationBuilder, CommandHandler, MessageHandler,
    filters, ConversationHandler
)
from telegram.request import HTTPXRequest
from bot_handlers import (
    start, main_menu, handle_question, handle_language
)
from bot_config import (
    MAIN_MENU, ASK_QUESTION, CHANGE_LANG, logger
)
from knowledge_base import ensure_knowledge_base


def main():
    # Ensure knowledge base exists before starting the bot
    try:
        ensure_knowledge_base()
        logger.info("Knowledge base ready")
    except Exception as exc:
        logger.error(f"Knowledge base initialization failed: {exc}")
        raise

    token = os.getenv("TELEGRAM_TOKEN")
    if not token:
        logger.error("Telegram token not found!")
        raise RuntimeError("Telegram token is missing")

    request = HTTPXRequest(
        connect_timeout=20.0,
        read_timeout=20.0,
        write_timeout=20.0,
        pool_timeout=20.0
    )
    application = (
        ApplicationBuilder()
        .token(token)
        .request(request)
        .get_updates_request(request)
        .build()
    )

    conv_handler = ConversationHandler(
        entry_points=[CommandHandler('start', start)],
        states={
            MAIN_MENU: [MessageHandler(filters.TEXT & ~filters.COMMAND, main_menu)],
            ASK_QUESTION: [MessageHandler(filters.TEXT & ~filters.COMMAND, handle_question)],
            CHANGE_LANG: [MessageHandler(filters.TEXT & ~filters.COMMAND, handle_language)]
        },
        fallbacks=[CommandHandler('start', start)],
        allow_reentry=True
    )

    application.add_handler(conv_handler)
    application.add_error_handler(lambda update, context: logger.exception("Unhandled error", exc_info=context.error))

    logger.info("Starting bot...")
    application.run_polling()


if __name__ == '__main__':
    main()

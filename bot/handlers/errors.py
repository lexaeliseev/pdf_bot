from aiogram import types
from aiogram.utils.exceptions import TelegramAPIError

from bot.handlers.documents import logger


async def handle_other_messages(message: types.Message):
    """
    Обработчик всех остальных сообщений
    """
    await message.answer("🤖 Отправьте мне PDF файл для начала работы или используйте /help для справки.")


async def telegram_error_handler(update: types.Update, exception: TelegramAPIError):
    """
    Глобальный обработчик ошибок Telegram API
    """
    logger.error(f"Telegram API error: {exception}")
    return True

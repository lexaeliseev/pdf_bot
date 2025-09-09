import logging
from aiogram import Bot, Dispatcher, types
from aiogram.contrib.fsm_storage.memory import MemoryStorage
from aiogram.utils import executor

from config.config import config
from bot.filters.document_filter import IsPDFFilter
from bot.states.pdf_states import PDFStates
from bot.handlers import commands, documents, errors

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def setup_handlers(dp: Dispatcher):
    """Настройка обработчиков"""
    # Команды
    dp.register_message_handler(commands.send_welcome, commands=['start', 'help'])
    dp.register_message_handler(commands.cancel_handler, commands=['cancel'], state='*')

    # Документы
    dp.register_message_handler(documents.handle_document, IsPDFFilter(), content_types=types.ContentType.DOCUMENT)
    dp.register_message_handler(documents.process_start_page, state=PDFStates.waiting_for_start_page)
    dp.register_message_handler(documents.process_end_page, state=PDFStates.waiting_for_end_page)

    # Прочие сообщения
    dp.register_message_handler(errors.handle_other_messages)


def setup_filters(dp: Dispatcher):
    """Настройка фильтров"""
    dp.filters_factory.bind(IsPDFFilter)


async def on_startup(dp: Dispatcher):
    """Действия при запуске бота"""
    logger.info("Бот запущен")
    setup_filters(dp)
    setup_handlers(dp)


async def on_shutdown(dp: Dispatcher):
    """Действия при остановке бота"""
    logger.info("Бот остановлен")
    await dp.storage.close()
    await dp.storage.wait_closed()


def main():
    """Основная функция запуска бота"""
    try:
        config.validate()

        bot = Bot(token=config.BOT_TOKEN)
        storage = MemoryStorage()
        dp = Dispatcher(bot, storage=storage)

        executor.start_polling(
            dp,
            on_startup=on_startup,
            on_shutdown=on_shutdown,
            skip_updates=True
        )

    except Exception as e:
        logger.error(f"Ошибка запуска бота: {e}")
        raise


if __name__ == '__main__':
    main()
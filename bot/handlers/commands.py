from aiogram import types
from aiogram.dispatcher import FSMContext


async def send_welcome(message: types.Message):
    """
    Обработчик команд /start и /help
    """
    welcome_text = """
    👋 Привет! Я бот для обрезки PDF файлов.

    📋 Как работать со мной:
    1. Отправьте мне PDF файл
    2. Укажите номер начальной страницы
    3. Укажите номер конечной страницы

    Я обрежу файл и отправлю вам только выбранные страницы!

    ⚠️ Внимание: 
    - Принимаются только PDF файлы, другие файлы будут проигнорированы
    - Начальная страница должна быть меньше или равна конечной
    """
    await message.answer(welcome_text)


async def cancel_handler(message: types.Message, state: FSMContext):
    """
    Обработчик команды /cancel
    """
    current_state = await state.get_state()
    if current_state is None:
        await message.answer("Нет активных операций для отмены")
        return

    await state.finish()
    await message.answer("Операция отменена")

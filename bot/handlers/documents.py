import logging
from aiogram import types
from aiogram.dispatcher import FSMContext

from bot.states.pdf_states import PDFStates
from bot.services.pdf_processor import PDFProcessor

logger = logging.getLogger(__name__)


async def handle_document(message: types.Message, state: FSMContext):
    """
    Обработчик получения PDF документа
    """
    document = message.document

    # Сохраняем информацию о файле в состоянии
    async with state.proxy() as data:
        data['file_id'] = document.file_id
        data['file_name'] = document.file_name

    await PDFStates.waiting_for_start_page.set()
    await message.answer("✅ PDF файл принят! Теперь введите номер начальной страницы:")


async def process_start_page(message: types.Message, state: FSMContext):
    """
    Обработчик ввода начальной страницы
    """
    try:
        start_page = int(message.text)
        if start_page < 1:
            await message.answer("❌ Номер страницы должен быть положительным числом. Попробуйте снова:")
            return

        async with state.proxy() as data:
            data['start_page'] = start_page

        await PDFStates.next()
        await message.answer("✅ Начальная страница принята! Теперь введите номер конечной страницы:")

    except ValueError:
        await message.answer("❌ Пожалуйста, введите корректный номер страницы (целое число):")


async def process_end_page(message: types.Message, state: FSMContext):
    """
    Обработчик ввода конечной страницы и обработка PDF
    """
    try:
        end_page = int(message.text)

        async with state.proxy() as data:
            start_page = data['start_page']
            file_id = data['file_id']
            original_filename = data['file_name']

            if end_page < start_page:
                await message.answer("❌ Конечная страница не может быть меньше начальной. Попробуйте снова:")
                return

        # Скачиваем файл
        file = await message.bot.get_file(file_id)
        downloaded_file = await message.bot.download_file(file.file_path)
        file_data = downloaded_file.read()

        # Обрабатываем PDF
        await message.answer("⏳ Обрабатываю файл...")

        try:
            output_pdf, new_filename = await PDFProcessor.process_pdf(
                file_data, start_page, end_page, original_filename
            )

            # Отправляем обработанный файл
            await message.answer_document(
                types.InputFile(output_pdf, filename=new_filename),
                caption=f"✅ Файл обрезан! Страницы: {start_page}-{end_page}"
            )

        except Exception as e:
            await message.answer(f"❌ {str(e)}")

        # Завершаем состояние
        await state.finish()

    except ValueError:
        await message.answer("❌ Пожалуйста, введите корректный номер страницы (целое число):")

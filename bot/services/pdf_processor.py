import PyPDF2
from io import BytesIO
from typing import Tuple


class PDFProcessor:
    @staticmethod
    async def process_pdf(file_data: bytes, start_page: int, end_page: int, original_filename: str) -> \
            Tuple[BytesIO, str]:
        """
        Обрабатывает PDF файл: обрезает указанные страницы
        """
        try:
            input_pdf = BytesIO(file_data)
            output_pdf = BytesIO()

            # Читаем PDF
            pdf_reader = PyPDF2.PdfReader(input_pdf)
            total_pages = len(pdf_reader.pages)

            # Проверяем корректность номеров страниц
            if start_page > total_pages or end_page > total_pages:
                raise ValueError(f"В файле только {total_pages} страниц")

            if start_page < 1 or end_page < 1:
                raise ValueError("Номера страниц должны быть положительными")

            if end_page < start_page:
                raise ValueError("Конечная страница не может быть меньше начальной")

            # Создаем writer для нового PDF
            pdf_writer = PyPDF2.PdfWriter()

            # Добавляем нужные страницы
            for page_num in range(start_page - 1, end_page):
                page = pdf_reader.pages[page_num]
                pdf_writer.add_page(page)

            # Сохраняем в BytesIO
            pdf_writer.write(output_pdf)
            output_pdf.seek(0)

            # Создаем имя для нового файла
            base_name = original_filename.rsplit('.', 1)[0]
            new_filename = f"{base_name}_pages_{start_page}-{end_page}.pdf"

            return output_pdf, new_filename

        except Exception as e:
            raise Exception(f"Ошибка обработки PDF: {str(e)}")

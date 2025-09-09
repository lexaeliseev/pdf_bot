from aiogram import types
from aiogram.dispatcher.filters import BoundFilter


class IsPDFFilter(BoundFilter):
    key = 'is_pdf'

    async def check(self, message: types.Message) -> bool:
        if not message.document:
            return False

        document = message.document
        return document.file_name and document.file_name.lower().endswith('.pdf')

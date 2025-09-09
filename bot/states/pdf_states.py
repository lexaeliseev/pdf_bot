from aiogram.dispatcher.filters.state import State, StatesGroup


class PDFStates(StatesGroup):
    waiting_for_pdf = State()
    waiting_for_start_page = State()
    waiting_for_end_page = State()

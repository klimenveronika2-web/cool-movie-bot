from aiogram.utils.keyboard import ReplyKeyboardBuilder
from aiogram.types import KeyboardButton
from data import get_films
import logging
logger = logging.getLogger(__name__)
"""imports ^^^"""

"""actual keyboard vvv"""
def create_keyboard_reply() -> str:
    data = get_films()
    builder = ReplyKeyboardBuilder()
    for film in data:
        builder.add(KeyboardButton(text=film["name"]))
    builder.adjust(2)
    logging.info("User used the keyboard for faster access")
    return builder.as_markup()
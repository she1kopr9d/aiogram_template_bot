
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

main_menu = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="📈 Анализ", callback_data="analyze")],
    [InlineKeyboardButton(text="💰 Торговля", callback_data="trade")],
    [InlineKeyboardButton(text="💼 Портфель", callback_data="portfolio")]
])

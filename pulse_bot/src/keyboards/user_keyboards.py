from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

start_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Отзыв")],
        [KeyboardButton(text="Помощь")]
    ], resize_keyboard = True
)
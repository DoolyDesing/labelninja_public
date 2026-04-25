from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

confirm = InlineKeyboardMarkup(inline_keyboard=[
	[ InlineKeyboardButton(text='Да', callback_data='yes'), InlineKeyboardButton(text='Нет', callback_data='no') ]
])

pro_payment = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text='💳 Оплатить', callback_data='pro_payment')
    ]
])
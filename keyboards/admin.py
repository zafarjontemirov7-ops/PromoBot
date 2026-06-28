from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

admin_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="➕ Promo qo'shish"),
            KeyboardButton(text="🗑 Promo o'chirish")
        ],
        [
            KeyboardButton(text="📋 Promo ro'yxati"),
            KeyboardButton(text="📢 Reklama yuborish")
        ],
        [
            KeyboardButton(text="👥 Statistika"),
            KeyboardButton(text="💰 Balans qo'shish")
        ],
        [
            KeyboardButton(text="➖ Balans ayirish"),
            KeyboardButton(text="💳 Karta o'zgartirish")
        ],
        [
            KeyboardButton(text="🏠 Asosiy menyu")
        ]
    ],
    resize_keyboard=True,
    input_field_placeholder="Admin panel"
)

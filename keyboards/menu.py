from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="👤 Profil"),
            KeyboardButton(text="🎁 Promo olish")
        ],
        [
            KeyboardButton(text="🔗 Odam qo'shish"),
            KeyboardButton(text="💳 Pul solish")
        ]
    ],
    resize_keyboard=True,
    input_field_placeholder="Kerakli bo'limni tanlang..."
)

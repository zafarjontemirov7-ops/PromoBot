from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton

from database import get_balance, spend_balance, get_promo

router = Router()

PRICES = {
    "Madaniy hordiq": 8000,
    "Birinchi muhabbat": 11000,
    "Uchta chiziq": 10000,
    "Temka": 14000,
    "Chill yigit": 8000,
    "Men va akam": 10000,
    "Altushka": 19000,
    "JOJO": 25000,
    "PASS": 10000
}


@router.message(F.text == "🎁 Promo olish")
async def promo_menu(message: Message):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🎁 Madaniy hordiq — 8000", callback_data="Madaniy hordiq")],
            [InlineKeyboardButton(text="💕 Birinchi muhabbat — 11000", callback_data="Birinchi muhabbat")],
            [InlineKeyboardButton(text="📏 Uchta chiziq — 10000", callback_data="Uchta chiziq")],
            [InlineKeyboardButton(text="😎 Temka — 14000", callback_data="Temka")],
            [InlineKeyboardButton(text="🧊 Chill yigit — 8000", callback_data="Chill yigit")],
            [InlineKeyboardButton(text="👬 Men va akam — 10000", callback_data="Men va akam")],
            [InlineKeyboardButton(text="🔥 Altushka — 19000", callback_data="Altushka")],
            [InlineKeyboardButton(text="🎁 PASS — 10000 ", callback_data="PASS")],
            [InlineKeyboardButton(text="👑 JOJO — 25000", callback_data="JOJO")]
        ]
    )

    await message.answer(
        "🎁 Promo turini tanlang:",
        reply_markup=keyboard
    )


@router.callback_query(F.data.in_(PRICES.keys()))
async def promo_buy(callback: CallbackQuery):

    promo = callback.data
    narx = PRICES[promo]

    balans = get_balance(callback.from_user.id)

    # DEBUG
    print(f"ID={callback.from_user.id}")
    print(f"Balans={balans}")
    print(f"Narx={narx}")

    if balans < narx:
        await callback.answer(
            f"Balans: {balans} so'm\nKerak: {narx} so'm",
            show_alert=True
        )
        return

    if not spend_balance(callback.from_user.id, narx):
        await callback.answer("❌ Balansni yechishda xatolik!", show_alert=True)
        return

    code = get_promo(promo)

    if code is None:
        await callback.answer("❌ Ushbu keys uchun promo qolmagan!", show_alert=True)
        return

    await callback.message.answer(
        f"""✅ Promo olindi!

🎮 Keys: {promo}

🔑 Promo:
`{code}`

💰 {narx} so'm yechildi.""",
        parse_mode="Markdown"
    )

    await callback.answer()

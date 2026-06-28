from aiogram import Router, F
from aiogram.types import Message

router = Router()

CARD_NUMBER = "5614681010299026"
CARD_OWNER = "ABDULLAJON MAXSUTALIYEV"


@router.message(F.text == "💳 Pul solish")
async def payment(message: Message):
    await message.answer(
        f"""
💳 Pul solish

💳 Karta raqami:
<code>{CARD_NUMBER}</code>

👤 Karta egasi:
<b>{CARD_OWNER}</b>

✅ To'lov qilganingizdan so'ng chekni yuboring.
""",
        parse_mode="HTML"
    )

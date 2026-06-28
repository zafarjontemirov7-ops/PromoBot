from aiogram import Router, F
from aiogram.types import Message

from database import get_balance, get_referrals

router = Router()


@router.message(F.text == "👤 Profil")
async def profile(message: Message):

    balance = get_balance(message.from_user.id)
    referrals = get_referrals(message.from_user.id)

    bot_username = (await message.bot.get_me()).username

    text = f"""
👤 <b>Sizning profilingiz</b>
🆔 ID: <code>{message.from_user.id}</code>
👤 Ism: {message.from_user.full_name}
💰 Balans: <b>{balance}</b> so'm
👥 Taklif qilganlar: <b>{referrals}</b> ta
"""

    await message.answer(
        text,
        parse_mode="HTML"
    )

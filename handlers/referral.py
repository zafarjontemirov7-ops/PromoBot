from aiogram import Router, F
from aiogram.types import Message

router = Router()


@router.message(F.text == "🔗 Odam qo'shish")
async def referral(message: Message):

    bot = await message.bot.get_me()

    link = f"https://t.me/{bot.username}?start={message.from_user.id}"

    text = f"""
👥 <b>Referal tizimi</b>

💰 Har bir taklif qilgan do'stingiz uchun
<b>1000 so'm</b> olasiz.

🔗 Sizning havolangiz:

<code>{link}</code>

📤 Havolani do'stlaringizga yuboring va pul ishlang!
"""

    await message.answer(
        text,
        parse_mode="HTML"
    )

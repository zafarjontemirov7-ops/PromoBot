from aiogram import Router, F
from aiogram.types import Message

from config import ADMIN_ID
from database import add_promo

router = Router()


@router.message(F.text == "/admin")
async def admin_panel(message: Message):

    if message.from_user.id != ADMIN_ID:
        return

    text = """
👑 Admin Panel

Promo qo'shish uchun:

/addpromo

Statistika uchun:

/stats
"""

    await message.answer(text)


@router.message(F.text.startswith("/addpromo"))
async def addpromo(message: Message):

    if message.from_user.id != ADMIN_ID:
        return

    text = """
Promo qo'shish formati:

/addpromo JOJO ABCD123

Misol:

/addpromo JOJO HSD82K

yoki

/addpromo Temka KAS82D
"""

    await message.answer(text)


@router.message(F.text.regexp(r"^/addpromo\s"))
async def savepromo(message: Message):

    if message.from_user.id != ADMIN_ID:
        return

    args = message.text.split()

    if len(args) < 3:
        return

    category = args[1]
    code = args[2]

    add_promo(category, code)

    await message.answer(
        f"✅ Promo qo'shildi.\n\n"
        f"Kategoriya: {category}\n"
        f"Kod: {code}"
    )

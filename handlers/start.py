from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from aiogram.exceptions import TelegramBadRequest

from database import add_user, user_exists

router = Router()

CHANNEL = "@itachibull"


async def send_menu(message: Message):
    kb = ReplyKeyboardBuilder()

    kb.button(text="👤 Profil")
    kb.button(text="🎁 Promo olish")
    kb.button(text="🔗 Odam qo'shish")
    kb.button(text="💳 Pul solish")

    kb.adjust(2)

    await message.answer(
        f"""
👋 Assalomu alaykum, <b>{message.from_user.full_name}</b>!

🎁 Ushbu bot orqali do'stlaringizni taklif qilib pul ishlashingiz mumkin.

💰 Har bir taklif qilgan do'stingiz uchun <b>1000 so'm</b> beriladi.

🎮 Balansingiz orqali promo kodlarni xarid qilishingiz mumkin.
""",
        parse_mode="HTML",
        reply_markup=kb.as_markup(resize_keyboard=True)
    )


@router.message(CommandStart())
async def start(message: Message):

    args = message.text.split()
    referrer = None

    if len(args) > 1:
        try:
            referrer = int(args[1])
        except:
            referrer = None

    try:
        member = await message.bot.get_chat_member(
            CHANNEL,
            message.from_user.id
        )

        if member.status in ["left", "kicked"]:

            keyboard = InlineKeyboardMarkup(
                inline_keyboard=[
                    [
                        InlineKeyboardButton(
                            text="📢 Kanalga obuna bo'lish",
                            url="https://t.me/itachibull"
                        )
                    ],
                    [
                        InlineKeyboardButton(
                            text="✅ Tekshirish",
                            callback_data="check_sub"
                        )
                    ]
                ]
            )

            await message.answer(
                "❗ Botdan foydalanish uchun avval kanalga obuna bo'ling.",
                reply_markup=keyboard
            )
            return

    except TelegramBadRequest:
        await message.answer(
            "❌ Bot kanalni tekshira olmadi.\n\nBotni kanalga admin qilib qo'ying."
        )
        return

    if not user_exists(message.from_user.id):

        if referrer == message.from_user.id:
            referrer = None

        add_user(
            message.from_user.id,
            message.from_user.full_name,
            message.from_user.username,
            referrer
        )

        if referrer:
            try:
                await message.bot.send_message(
                    referrer,
                    f"""🎉 Tabriklaymiz!

👤 Siz {message.from_user.full_name} ni botga taklif qildingiz.

💰 Hisobingizga 1000 so'm qo'shildi!"""
                )
            except:
                pass

    await send_menu(message)


@router.callback_query(F.data == "check_sub")
async def check_sub(callback: CallbackQuery):

    try:
        member = await callback.bot.get_chat_member(
            CHANNEL,
            callback.from_user.id
        )

        if member.status in ["left", "kicked"]:
            await callback.answer(
                "❌ Siz hali kanalga obuna bo'lmagansiz!",
                show_alert=True
            )
            return

    except TelegramBadRequest:
        await callback.answer(
            "❌ Kanal tekshirilmadi!",
            show_alert=True
        )
        return

    await callback.message.delete()

    kb = ReplyKeyboardBuilder()

    kb.button(text="👤 Profil")
    kb.button(text="🎁 Promo olish")
    kb.button(text="🔗 Odam qo'shish")
    kb.button(text="💳 Pul solish")

    kb.adjust(2)

    await callback.message.answer(
        f"""
👋 Assalomu alaykum, <b>{callback.from_user.full_name}</b>!

🎁 Ushbu bot orqali do'stlaringizni taklif qilib pul ishlashingiz mumkin.

💰 Har bir taklif qilgan do'stingiz uchun <b>1000 so'm</b> beriladi.

🎮 Balansingiz orqali promo kodlarni xarid qilishingiz mumkin.
""",
        parse_mode="HTML",
        reply_markup=kb.as_markup(resize_keyboard=True)
    )

    await callback.answer("✅ Obuna tasdiqlandi!")

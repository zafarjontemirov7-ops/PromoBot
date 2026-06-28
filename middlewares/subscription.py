from aiogram import BaseMiddleware
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.exceptions import TelegramBadRequest

CHANNEL = "@itachibull"


class SubscriptionMiddleware(BaseMiddleware):

    async def __call__(self, handler, event, data):

        user = event.from_user
        bot = data["bot"]

        try:
            member = await bot.get_chat_member(CHANNEL, user.id)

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

                text = "❗ Botdan foydalanish uchun kanalga obuna bo'ling."

                if isinstance(event, Message):
                    await event.answer(text, reply_markup=keyboard)
                else:
                    await event.message.answer(text, reply_markup=keyboard)
                    await event.answer()

                return

        except TelegramBadRequest:
            pass

        return await handler(event, data)

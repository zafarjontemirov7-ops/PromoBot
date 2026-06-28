import asyncio
import logging

from aiogram import Bot, Dispatcher
from config import BOT_TOKEN

from handlers.start import router as start_router
from handlers.profile import router as profile_router
from handlers.referral import router as referral_router
from handlers.promo import router as promo_router
from handlers.payment import router as payment_router
from handlers.admin import router as admin_router


async def main():
    logging.basicConfig(level=logging.INFO)

    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    # Routerlar
    dp.include_router(start_router)
    dp.include_router(profile_router)
    dp.include_router(referral_router)
    dp.include_router(promo_router)
    dp.include_router(payment_router)
    dp.include_router(admin_router)

    print("✅ Bot ishga tushdi!")

    await dp.start_polling(bot)
6

if __name__ == "__main__":
    asyncio.run(main())

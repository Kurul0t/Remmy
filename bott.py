import asyncio
import logging
from aiogram import Bot, Dispatcher, F
from aiogram.client.bot import DefaultBotProperties
from aiogram.exceptions import TelegramNetworkError
from config_read import config
from handlers import u_commands, note, ifer
from callbacks import callr

# Налаштування логування
logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s")


async def main():
    logging.info("Запуск бота...")
    bot = Bot(config.bot_token.get_secret_value(),
              default=DefaultBotProperties(parse_mode='HTML'))
    dp = Dispatcher()

    # Підключення роутерів
    dp.include_routers(
        u_commands.router,
        callr.router,
        note.router
    )

    await bot.delete_webhook(drop_pending_updates=True)
    logging.info("Вебхук видалено. Початок роботи в режимі long polling.")

    # Фонове завдання
    asyncio.create_task(ifer.check_periodically(bot))

    try:
        await dp.start_polling(bot)
    except TelegramNetworkError as e:
        logging.error(f"Помилка мережі: {e}")
    except asyncio.CancelledError:
        logging.warning("Завдання було скасовано.")
    except Exception as e:
        logging.exception(f"Непередбачена помилка: {e}")
    finally:
        logging.info("Закриття підключення до бота...")
        await bot.close()
        await dp.storage.close()
        logging.info("Бот зупинено.")

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logging.info("Бот зупинено вручну.")

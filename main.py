import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder

# Токен твоего бота Кузи
TOKEN = "8765048102:AAHoxb71y27wxSdfiggfnRBDL5n_uj0YlT0"

# ID твоего канала «Заначка Кузи» (уже с -100, как надо!)
CHANNEL_ID = -1003918508070

# Ссылка на твой канал из скриншота
CHANNEL_URL = "https://t.me/tema55_test_channel"

# Ссылка на файл-подарок или промокод (сюда потом вставишь свою ссылку)
GIFT_URL = "https://disk.yandex.ru/d/твой_файл"

logging.basicConfig(level=logging.INFO)
bot = Bot(token=TOKEN)
dp = Dispatcher()

# Функция проверки подписки на канал
async def check_subscription(user_id: int) -> bool:
    try:
        member = await bot.get_chat_member(chat_id=CHANNEL_ID, user_id=user_id)
        if member.status in ['creator', 'administrator', 'member']:
            return True
        return False
    except Exception as e:
        logging.error(f"Ошибка проверки подписки: {e}")
        return False

@dp.message(Command("start"))
async def start_cmd(message: types.Message):
    user_id = message.from_user.id
    is_subbed = await check_subscription(user_id)
    
    if is_subbed:
        await message.answer(
            f"🤖 Домовёнок Кузя приветствует тебя! \n"
            f"Ты уже подписан на канал «Заначка Кузи», держи свой подарок: {GIFT_URL}"
        )
    else:
        builder = InlineKeyboardBuilder()
        builder.row(types.InlineKeyboardButton(text="1. Подписаться на канал 📢", url=CHANNEL_URL))
        builder.row(types.InlineKeyboardButton(text="2. Проверить подписку и забрать 🎁", callback_data="check_sub"))
        
        await message.answer(
            "👋 Привет! Я бот Кузя. Чтобы получить секретный ништяк, "
            "тебе нужно подписаться на наш Telegram-канал. \n\n"
            "Жми кнопку ниже, подписывайся и забирай подарок!",
            reply_markup=builder.as_markup()
        )

@dp.callback_query(lambda c: c.data == "check_sub")
async def process_check_sub(callback_query: types.CallbackQuery):
    user_id = callback_query.from_user.id
    is_subbed = await check_subscription(user_id)
    
    if is_subbed:
        await bot.edit_message_text(
            chat_id=user_id,
            message_id=callback_query.message.message_id,
            text=f"🎉 Ура! Подписка подтверждена. \nКузя выдает твой ништяк: {GIFT_URL}"
        )
    else:
        await callback_query.answer("❌ Кузю не обманешь! Ты ещё не подписался на канал.", show_alert=True)

if __name__ == "__main__":
    dp.run_polling(bot)

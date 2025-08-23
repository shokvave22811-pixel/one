from aiogram import Bot, Dispatcher, executor, types
from  aiogram.types.webhook_info import WebhookInfo

bot = Bot('8404030282:AAEQtHv7SnZiEGbH_9PHuHSse5CdJyX7mXc')
dp = Dispatcher(bot)

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    markup = types.ReplyKeyboardMarkup()
    markup.add(types.KeyboardButton('открыть веб страницу', web_app=WebhookInfo(url='https://shokvave22811-pixel.github.io/fhrdthtdh/')))
    await message.answer('привет, мой друг ', reply_markup= markup)

executor.start_polling(dp)
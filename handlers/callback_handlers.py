# -*- coding: utf-8 -*-

import telebot
from handlers.base import BaseHandler
from utils.logger import logger

class CallbackHandler(BaseHandler):
    def register(self):
        self.bot.callback_query_handler(func=lambda call: True)(self.handle_callback)
        logger.info('CallbackHandler: зарегистрирован')

    def handle_callback(self, call: telebot.types.CallbackQuery):
        logger.info(f'Callback от {call.from_user.id}: {call.data}')
        if call.data == 'info':
            text = "Бот создан на pyTelegramBotAPI в учебных целях."
        elif call.data == 'help':
            text = "Используйте команду /help."
        elif call.data == 'cancel':
            text = "❌ Отменено."
        else:
            text = f"⚠️ Неизвестный запрос: {call.data}"
        self.bot.edit_message_text(text, chat_id=call.message.chat.id, message_id=call.message.message_id)
        self.bot.answer_callback_query(call.id)
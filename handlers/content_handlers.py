# -*- coding: utf-8 -*-

import telebot
from handlers.base import BaseHandler
from utils.logger import logger

class ContentHandler(BaseHandler):
    def register(self):
        self.bot.message_handler(func=self._is_simple_text)(self.handle_text)
        self.bot.message_handler(content_types=['photo'])(self.handle_photo)
        self.bot.message_handler(content_types=['location'])(self.handle_location)
        logger.info('ContentHandler: зарегистрирован')

    def _is_simple_text(self, message):
        if not message.text:
            return False
        if message.text.startswith('/'):
            return False
        # Игнорируем кнопки меню
        if message.text in ['📋 Помощь', 'ℹ️ О проекте', '📍 Отправить геопозицию', '🌤️ Погода']:
            return False
        return True

    def handle_text(self, message):
        text = message.text.lower()
        if any(g in text for g in ['привет', 'hello', 'hi']):
            self.bot.reply_to(message, f"👋 Привет, {message.from_user.first_name}!")
        elif 'что ты умеешь' in text:
            self.bot.reply_to(message, "Я умею: /start, /help, /weather, обрабатывать фото и геопозиции.")
        else:
            self.bot.reply_to(message, f"📝 Вы написали: {message.text[:50]}\nВведите /help.")

    def handle_photo(self, message):
        photo = message.photo[-1]
        self.bot.reply_to(message, f"🖼️ Фото получено!\nРазмер: {photo.width}x{photo.height}, {photo.file_size} байт.")
        logger.info(f'Фото от {message.from_user.id}')

    def handle_location(self, message):
        loc = message.location
        link = f"https://www.google.com/maps?q={loc.latitude},{loc.longitude}"
        self.bot.reply_to(message, f"📍 Координаты: {loc.latitude}, {loc.longitude}\n[Карта]({link})", parse_mode='Markdown')
        logger.info(f'Геопозиция от {message.from_user.id}')
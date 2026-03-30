# -*- coding: utf-8 -*-

import telebot
from handlers.base import BaseHandler
from keyboards.reply_keyboards import get_main_menu_keyboard
from keyboards.inline_keyboards import get_actions_keyboard
from services.weather_service import get_weather
from utils.logger import logger


class CommandHandler(BaseHandler):
    """Обработчик команд и кнопок главного меню"""
    
    def register(self):
        """Регистрация всех обработчиков команд"""
        self.bot.message_handler(commands=['start'])(self.start_command)
        self.bot.message_handler(commands=['help'])(self.help_command)
        self.bot.message_handler(commands=['about'])(self.about_command)
        self.bot.message_handler(commands=['weather'])(self.weather_command)
        
        self.bot.message_handler(func=lambda m: m.text == '📋 Помощь')(self.help_command)
        self.bot.message_handler(func=lambda m: m.text == 'ℹ️ О проекте')(self.about_command)
        self.bot.message_handler(func=lambda m: m.text == '📍 Отправить геопозицию')(self.handle_location_button)
        self.bot.message_handler(func=lambda m: m.text == '🌤️ Погода')(self.handle_weather_button)
        
        self.bot.message_handler(func=lambda m: m.text and m.text.startswith('/'))(self.unknown_command_handler)
        
        logger.info('CommandHandler: все обработчики зарегистрированы')
    
    def start_command(self, message: telebot.types.Message):
        user_name = message.from_user.first_name or message.from_user.username or "пользователь"
        
        welcome_text = (
            f"🌟 *Добро пожаловать, {user_name}!*\n\n"
            f"Я — демонстрационный бот.\n"
            f"Введите /help для просмотра доступных команд."
        )
        
        self.bot.send_message(
            message.chat.id,
            welcome_text,
            parse_mode='Markdown',
            reply_markup=get_main_menu_keyboard()
        )
        
        inline_text = (
            "🔘 *Инлайн-клавиатура*\n\n"
            "Нажмите на любую кнопку ниже."
        )
        
        self.bot.send_message(
            message.chat.id,
            inline_text,
            parse_mode='Markdown',
            reply_markup=get_actions_keyboard()
        )
        
        logger.info(f'Пользователь {message.from_user.id} ({user_name}) запустил бота')
    
    def help_command(self, message: telebot.types.Message):
        help_text = (
            "📋 *Справка*\n\n"
            "*/Команды:*\n"
            "/start — приветствие\n"
            "/help — эта справка\n"
            "/about — о проекте\n"
            "/weather [город] — прогноз погоды\n\n"
            "💬 *Текст:* напишите \"привет\" или \"что ты умеешь\"\n"
            "🖼️ *Фото:* отправьте любое изображение\n"
            "📍 *Геопозиция:* используйте кнопку в меню"
        )
        
        self.bot.send_message(message.chat.id, help_text, parse_mode='Markdown')
        logger.info(f'Пользователь {message.from_user.id} открыл справку')
    
    def about_command(self, message: telebot.types.Message):
        about_text = (
            "🤖 *О проекте*\n\n"
            "Телеграм-бот создан в рамках индивидуального проекта.\n\n"
            "📚 *Технологии:*\n"
            "• Python 3.10+\n"
            "• pyTelegramBotAPI\n"
            "• python-dotenv\n"
            "• OpenWeatherMap API\n\n"
            "🎯 *Цель:* создание шаблона для разработки собственных ботов."
        )
        
        self.bot.send_message(message.chat.id, about_text, parse_mode='Markdown')
        logger.info(f'Пользователь {message.from_user.id} запросил информацию о проекте')
    
    def weather_command(self, message: telebot.types.Message):
        parts = message.text.split(maxsplit=1)
        
        if len(parts) < 2:
            self.bot.reply_to(
                message,
                "🌤️ *Прогноз погоды*\n\nУкажите город:\n`/weather Москва`",
                parse_mode='Markdown'
            )
            return
        
        city = parts[1].strip()
        
        status_msg = self.bot.reply_to(message, f"🔍 Ищу погоду в {city}...")
        result = get_weather(city)
        
        self.bot.edit_message_text(
            result,
            chat_id=message.chat.id,
            message_id=status_msg.message_id,
            parse_mode='Markdown'
        )
        
        logger.info(f'Пользователь {message.from_user.id} запросил погоду для {city}')
    
    def handle_location_button(self, message: telebot.types.Message):
        self.bot.send_message(
            message.chat.id,
            "📍 Нажмите на кнопку ниже и разрешите доступ к геопозиции.",
            parse_mode='Markdown'
        )
        logger.info(f'Пользователь {message.from_user.id} запросил отправку геопозиции')
    
    def handle_weather_button(self, message: telebot.types.Message):
        self.bot.reply_to(
            message,
            "🌤️ Введите `/weather [город]`\nПример: `/weather Москва`",
            parse_mode='Markdown'
        )
    
    def unknown_command_handler(self, message: telebot.types.Message):
        self.bot.reply_to(
            message,
            f"❌ Команда *{message.text}* не распознана.\n\nВведите /help для просмотра команд.",
            parse_mode='Markdown'
        )
        logger.warning(f'Пользователь {message.from_user.id} ввел неизвестную команду: {message.text}')
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import signal
import sys
import telebot
from config.settings import BOT_TOKEN
from handlers import HandlerManager
from utils.logger import logger

def signal_handler(sig, frame):
    logger.info(f'Получен сигнал {sig}, завершение работы...')
    sys.exit(0)

def main():
    logger.info('=' * 50)
    logger.info('Запуск телеграм-бота')
    logger.info('=' * 50)
    
    bot = telebot.TeleBot(BOT_TOKEN)
    
    try:
        bot_info = bot.get_me()
        logger.info(f'Подключение успешно: @{bot_info.username}')
    except Exception as e:
        logger.error(f'Ошибка подключения: {e}')
        return
    
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    handler_manager = HandlerManager(bot)
    handler_manager.register_all()
    
    logger.info('Бот готов к работе, запуск long polling...')
    bot.infinity_polling()

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        logger.info('Бот остановлен')
    except Exception as e:
        logger.critical(f'Критическая ошибка: {e}')
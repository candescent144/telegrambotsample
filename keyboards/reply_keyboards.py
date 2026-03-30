# -*- coding: utf-8 -*-

import telebot

def get_main_menu_keyboard():
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=False)
    markup.row('📋 Помощь', 'ℹ️ О проекте')
    markup.row('🌤️ Погода', '📍 Отправить геопозицию')
    return markup

def get_remove_keyboard():
    return telebot.types.ReplyKeyboardRemove()
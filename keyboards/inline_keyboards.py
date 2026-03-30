# -*- coding: utf-8 -*-

import telebot

def get_actions_keyboard():
    markup = telebot.types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        telebot.types.InlineKeyboardButton('ℹ️ Инфо', callback_data='info'),
        telebot.types.InlineKeyboardButton('📋 Помощь', callback_data='help'),
        telebot.types.InlineKeyboardButton('❌ Отмена', callback_data='cancel')
    )
    return markup

def get_yes_no_keyboard():
    markup = telebot.types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        telebot.types.InlineKeyboardButton('✅ Да', callback_data='confirm_yes'),
        telebot.types.InlineKeyboardButton('❌ Нет', callback_data='confirm_no')
    )
    return markup
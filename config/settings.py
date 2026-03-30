# -*- coding: utf-8 -*-

import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv('BOT_TOKEN')
WEATHER_API_KEY = os.getenv('WEATHER_API_KEY', '')

if not BOT_TOKEN:
    raise ValueError('BOT_TOKEN не указан в переменных окружения')
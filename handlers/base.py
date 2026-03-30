# -*- coding: utf-8 -*-

from abc import ABC, abstractmethod
import telebot

class BaseHandler(ABC):
    def __init__(self, bot: telebot.TeleBot):
        self.bot = bot
    
    @abstractmethod
    def register(self):
        pass
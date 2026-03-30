# -*- coding: utf-8 -*-

from handlers.command_handlers import CommandHandler
from handlers.content_handlers import ContentHandler
from handlers.callback_handlers import CallbackHandler
from utils.logger import logger

class HandlerManager:
    def __init__(self, bot):
        self.bot = bot
        self.handlers = []
    
    def register_all(self):
        self.handlers = [
            CommandHandler(self.bot),
            ContentHandler(self.bot),
            CallbackHandler(self.bot),
        ]
        for handler in self.handlers:
            handler.register()
        logger.info(f'HandlerManager: зарегистрировано {len(self.handlers)} обработчиков')
import asyncio

from music_learning_scheduler.src.backend.cards.cards import CardHandler, Card, CardNodes
from music_learning_scheduler.src.backend.scheduler import Scheduler

from music_learning_scheduler.src.frontend.interface.window import MainWindow

class Player:
    def loop(self):
        
        # asyncs frontend + backend
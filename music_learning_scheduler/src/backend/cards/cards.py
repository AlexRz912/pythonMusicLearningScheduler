import json
import os
import threading
import time

from music_learning_scheduler.src.frontend.sounds.sound import Sound


class CardHandler:
    def __init__(self, window):
        self.jsonFile = None
        self.cardsObjects = []
        self.cardNodes = None
        self.metronome = Sound()
        self.window = window

        self.stop_event = threading.Event() # ?
        self.thread = None # ?

    def loadJsonCards(self):
        with open("data.json", "r", encoding="utf-8") as file:
            self.jsonFile = json.load(file)

    def start(self):
        if self.thread is not None and self.thread.is_alive(): # si self thread existe et est en vie, on return
            return

        self.stop_event.clear() # on "nettoie la thread" (stop + clean la mémoire ? || stop ? || clean ?)

        # on crée la thread
        self.thread = threading.Thread(
            target=self.loopOverCards,
            daemon=True
        )

        self.thread.start() # on start la thread

    def stop_to_play(self):
        self.stop_event.set()

    def parseJsonCards(self):
        for cardData in self.jsonFile:
            if cardData["createdAt"] == 1:
                card = Card(
                    cardData["name"],
                    cardData["createdAt"],
                    cardData["repeatCount"],
                    cardData["bpm"],
                    cardData["metronome_ticks"]
                )
                self.cardsObjects.append(card)

    def saveJsonCard(self):
        with open("data.json", "w", encoding="utf-8") as file:
            self.jsonFile = json.load(file)

    def initializeCardNodes(self):
        self.cardNodes = CardNodes()

    def loopOverCards(self):
        count = 0

        while not self.stop_event.is_set():
            self._selectCurrentCard(count)

            for i in range(10):
                if self.stop_event.is_set():
                    self.thread = None
                    return

                print(self.cardNodes.current.name)
                os.system("cls")

                # Attente interruptible de 10 secondes
                if self.stop_event.wait(10):
                    self.thread = None
                    return

            count += 1

        self.thread = None

    def _selectCurrentCard(self, count):
        if count == 0:
            self.cardNodes.updateCards(self.cardsObjects[count], False)
        else:
            self.cardNodes.updateCards(self.cardsObjects[count], True)


class Card:
    def __init__(self, name, createdAt, repeatCount, bpm, metronome_ticks):
        self.name = name
        self.createdAt = createdAt
        self.repeatCount = repeatCount
        self.bpm = bpm
        self.metronome_ticks = metronome_ticks


class CardNodes:
    def __init__(self):
        self.current = None
        self.prev = None
        self.next = None

    def updateCards(self, current, update_previous=True):
        if update_previous:
            self.prev = self.current

        self.current = current
        self.next = None
import asyncio

from music_learning_scheduler.src.backend.cards.cards import CardHandler
from music_learning_scheduler.src.frontend.interface.window import MainWindow


application = MainWindow()

handler = CardHandler(application)

handler.loadJsonCards()
handler.parseJsonCards()
handler.initializeCardNodes()


async def on_play_button_pressed():
    try:
        while True:
            play_cards = await application.on_play_button_pressed()

            if play_cards:
                handler.start()

    except asyncio.CancelledError:
        pass

async def on_back_button_pressed():
    try:
        while True:
            stop = await application.on_back_button_pressed()

            if stop:
                handler.stop_to_play()

    except asyncio.CancelledError:
        pass

application.loop.create_task(on_play_button_pressed())
application.loop.create_task(on_back_button_pressed())

application.mainloop()
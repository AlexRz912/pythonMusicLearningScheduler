import tkinter as tk
import asyncio

class SessionView(tk.Frame):
    def __init__(self, parent, window):
        super().__init__(parent)
        self.window = window
        self.play_event = asyncio.Event()
        self.back_event = asyncio.Event()

        tk.Button(
            self,
            text="Play",
            command=self.on_play
        ).pack()

        tk.Button(
            self,
            text="Back",
            command=self.on_stop_to_play
        ).pack()

    async def delete_listening_loop(self):
        await self.back_event.wait()
        self.back_event.clear()
        return True

    async def listening_loop(self):
        await self.play_event.wait()
        self.play_event.clear()
        return True

    def on_play(self):
        self.play_event.set()

    def on_stop_to_play(self):
        self.window.show("home")
        self.back_event.set()

import tkinter as tk
import asyncio

from music_learning_scheduler.src.frontend.interface.views.homeView import HomeView
from music_learning_scheduler.src.frontend.interface.views.editorView import EditorView
from music_learning_scheduler.src.frontend.interface.views.sessionView import SessionView
from music_learning_scheduler.src.frontend.interface.views.editorViews.addCardView import AddCardView
from music_learning_scheduler.src.frontend.interface.views.editorViews.editCardView import EditCardView


class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("MusicLearningScheduler")
        self.geometry("800x600")

        self.container = tk.Frame(self)
        self.container.pack(fill="both", expand=True)

        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.views = {}

        self._create_views()

        self.current_view = "home"
        self.show("home")

        self.loop = asyncio.new_event_loop() 
        # Crée une nouvelle boucle asyncio
        asyncio.set_event_loop(self.loop)
        # Passe la boucle asyncio au thread
        self.closing = False
        self._poll_asyncio()
        
        # Lance la récursion
        self.protocol("WM_DELETE_WINDOW", self.on_exit)

    async def on_play_button_pressed(self):
        return await self.views["session"].listening_loop()

    async def on_back_button_pressed(self):
        return await self.views["session"].delete_listening_loop()

    def _poll_asyncio(self):
        self.loop.call_soon(self.loop.stop)
        # Attends après un tick de loop
        self.loop.run_forever()
        # run pour toujours
        if not self.closing:
            self.after(10, self._poll_asyncio)
        # recursion

    def _create_views(self):
        views = {
            "home": HomeView,
            "editor": EditorView,
            "add_card_view": AddCardView,
            "edit_card_view": EditCardView,
            "session": SessionView,
        } 

        for name, View in views.items():
            view = View(self.container, self)

            self.views[name] = view

            view.grid(
                row=0,
                column=0,
                sticky="nsew"
            )

    def _check_session_view(self):
        return self.current_view == "session"

    def show(self, view_name):
        self.views[view_name].tkraise()
        self.current_view = view_name

    def on_exit(self):
        self.closing = True
        tasks = asyncio.all_tasks(self.loop)

        for task in tasks:
            task.cancel()

        self.loop.call_soon(self.loop.stop)
        self.loop.run_forever()

        self.loop.close()
        self.destroy()
import tkinter as tk
from music_learning_scheduler.src.frontend.interface.images.gif import AnimatedGif

class HomeView(tk.Frame):
    def __init__(self, parent, window):
        super().__init__(parent)

        self.window = window

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=1)

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=0)
        self.grid_columnconfigure(2, weight=0)
        self.grid_columnconfigure(3, weight=1)

        buttons = tk.Frame(self)
        buttons.grid(row=1, column=1, columnspan=2)

        buttons.grid_columnconfigure(0, weight=1, uniform="buttons")
        buttons.grid_columnconfigure(1, weight=1, uniform="buttons")

        gif = AnimatedGif(self, "john_mayer.gif")
        gif.grid(
                row=0,
                column=1,
                columnspan=2,
                pady=20
            )


        start_button = tk.Button(
            buttons,
            text="Session Start",
            width=20,
            command=lambda: self.window.show("session")
        )

        editor_button = tk.Button(
            buttons,
            text="Edit Cardset",
            width=20,
            command=lambda: self.window.show("editor")
        )

        start_button.grid(
            row=0,
            column=0,
            padx=(0, 80),
            pady=20,
            sticky="ew"
        )

        editor_button.grid(
            row=0,
            column=1,
            padx=(80, 0),
            pady=20,
            sticky="ew"
        )
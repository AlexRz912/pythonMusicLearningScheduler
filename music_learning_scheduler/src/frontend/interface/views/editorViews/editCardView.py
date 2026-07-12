import tkinter as tk
from tkinter import ttk

class EditCardView(tk.Frame):
    def __init__(self, parent, window):
        super().__init__(parent)

        self.window = window

        tk.Label(
            self,
            text="Edit a card"
        ).pack()

        cards = [
            "Card 1",
            "Card 2",
            "Card 3"
        ]

        self.card_selector = ttk.Combobox(
            self,
            values=cards,
            state="readonly"
        ).pack()

        tk.Button(
            self,
            text="Back",
            command=lambda: self.window.show("editor")
        ).pack()
        
    
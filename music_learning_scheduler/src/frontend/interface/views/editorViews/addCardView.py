import tkinter as tk

class AddCardView(tk.Frame):
    def __init__(self, parent, window):
        super().__init__(parent)

        self.window = window

        tk.Label(
            self,
            text="Add Card"
        ).pack()

        tk.Button(
            self,
            text="Back",
            command=lambda: self.window.show("editor")
        ).pack()
        
    
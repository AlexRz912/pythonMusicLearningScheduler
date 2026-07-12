import tkinter as tk

class EditorView(tk.Frame):
    def __init__(self, parent, window):
        super().__init__(parent)

        self.window = window

        tk.Label(
            self,
            text="Edit cardset"
        ).pack()

        tk.Button(
            self,
            text="Add card",
            command=lambda: self.window.show("add_card_view")
        ).pack()

        tk.Button(
            self,
            text="Edit existing card",
            command=lambda: self.window.show("edit_card_view")
        ).pack()

        tk.Button(
            self,
            text="Retour",
            command=lambda: self.window.show("home")
        ).pack()
        
    
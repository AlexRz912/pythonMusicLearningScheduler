import tkinter as tk

class Application:
    def __init__(self):
        self.root = tk.Tk()

        self.root.title("MusicLearningScheduler")
        self.root.geometry("800x600")
        self.root.resizable(False, False)

    def run(self):
        self.root.mainloop()
    
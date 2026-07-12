import tkinter as tk
from PIL import Image, ImageTk, ImageSequence


class AnimatedGif(tk.Label):
    def __init__(self, parent, path):
        super().__init__(parent)

        gif = Image.open(path)

        self.frames = [
            ImageTk.PhotoImage(frame.copy())
            for frame in ImageSequence.Iterator(gif)
        ]

        self.index = 0

        self.animate()

    def animate(self):
        self.configure(image=self.frames[self.index])

        self.index = (self.index + 1) % len(self.frames)

        self.after(50, self.animate)
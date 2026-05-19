import customtkinter as ctk
import random

class Waveform(ctk.CTkCanvas):

    def __init__(self, master, **kwargs):

        super().__init__(
            master,
            width=700,
            height=120,
            bg="#0b0f19",
            highlightthickness=0,
            **kwargs
        )

        self.animate()

    def animate(self):

        self.delete("all")

        x = 10

        for i in range(70):

            height = random.randint(20, 100)

            self.create_line(
                x,
                60 - height // 2,
                x,
                60 + height // 2,
                fill="#06b6d4",
                width=3
            )

            x += 10

        self.after(120, self.animate)
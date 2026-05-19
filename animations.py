import customtkinter as ctk
import math

class AnimatedOrb(ctk.CTkCanvas):

    def __init__(self, master, **kwargs):

        super().__init__(
            master,
            width=350,
            height=350,
            bg="#0b0f19",
            highlightthickness=0,
            **kwargs
        )

        self.angle = 0

        self.animate()

    def animate(self):

        self.delete("all")

        center_x = 175
        center_y = 175

        # outer rings
        for i in range(6):

            radius = 60 + i * 18

            offset = math.sin(
                math.radians(self.angle + i * 25)
            ) * 5

            self.create_oval(
                center_x - radius,
                center_y - radius + offset,
                center_x + radius,
                center_y + radius + offset,
                outline="#06b6d4",
                width=2
            )

        # center orb
        self.create_oval(
            120,
            120,
            230,
            230,
            fill="#7c3aed",
            outline="#06b6d4",
            width=4
        )

        self.angle += 3

        self.after(40, self.animate)
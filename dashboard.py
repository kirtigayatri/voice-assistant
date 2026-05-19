import customtkinter as ctk

from styles import CARD_COLOR

class DashboardCard(ctk.CTkFrame):

    def __init__(self, master, title, value):

        super().__init__(
            master,
            fg_color=CARD_COLOR,
            corner_radius=20,
            width=180,
            height=120
        )

        self.pack_propagate(False)

        title_label = ctk.CTkLabel(
            self,
            text=title,
            font=("Arial", 18)
        )

        title_label.pack(pady=(20, 10))

        value_label = ctk.CTkLabel(
            self,
            text=value,
            font=("Arial", 28, "bold")
        )

        value_label.pack()
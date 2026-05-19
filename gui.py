import customtkinter as ctk
import threading

from animations import AnimatedOrb
from waveform import Waveform
from dashboard import DashboardCard
from main import run_assistant
from styles import *

# ---------------- APP ----------------

ctk.set_appearance_mode("dark")

app = ctk.CTk()
app.geometry("1500x900")
app.title("Nova AI Assistant")
app.configure(fg_color=BG_COLOR)

# ---------------- SIDEBAR ----------------

sidebar = ctk.CTkFrame(
    app,
    width=220,
    fg_color=SIDEBAR_COLOR,
    corner_radius=0
)

sidebar.pack(side="left", fill="y")

logo = ctk.CTkLabel(
    sidebar,
    text="NOVA AI",
    font=("Arial", 30, "bold")
)

logo.pack(pady=40)

# ---------------- MAIN AREA ----------------

main_frame = ctk.CTkFrame(
    app,
    fg_color=BG_COLOR
)

main_frame.pack(
    side="left",
    fill="both",
    expand=True
)

# ---------------- CLEAR SCREEN ----------------

def clear_main():

    for widget in main_frame.winfo_children():
        widget.destroy()

# ---------------- DASHBOARD PAGE ----------------

def show_dashboard():

    clear_main()

    title = ctk.CTkLabel(
        main_frame,
        text="NOVA AI ASSISTANT",
        font=("Arial", 40, "bold")
    )

    title.pack(pady=20)

    # DASHBOARD CARDS

    cards_frame = ctk.CTkFrame(
        main_frame,
        fg_color=BG_COLOR
    )

    cards_frame.pack(pady=20)

    card1 = DashboardCard(
        cards_frame,
        "Commands",
        "128"
    )

    card1.pack(side="left", padx=20)

    card2 = DashboardCard(
        cards_frame,
        "AI Status",
        "ONLINE"
    )

    card2.pack(side="left", padx=20)

    card3 = DashboardCard(
        cards_frame,
        "Memory",
        "ACTIVE"
    )

    card3.pack(side="left", padx=20)

    # ORB

    orb = AnimatedOrb(main_frame)

    orb.pack(pady=20)

    # STATUS

    global status

    status = ctk.CTkLabel(
        main_frame,
        text="AI READY",
        font=("Arial", 24)
    )

    status.pack(pady=10)

    # BUTTON

    mic_button = ctk.CTkButton(
        main_frame,
        text="🎤 ACTIVATE NOVA",
        width=300,
        height=60,
        corner_radius=30,
        font=("Arial", 22, "bold"),
        fg_color=ACCENT,
        hover_color=ACCENT2,
        command=start_assistant
    )

    mic_button.pack(pady=20)

    # WAVEFORM

    wave = Waveform(main_frame)

    wave.pack(pady=20)

# ---------------- ASSISTANT PAGE ----------------

def show_assistant():

    clear_main()

    title = ctk.CTkLabel(
        main_frame,
        text="AI ASSISTANT",
        font=("Arial", 40, "bold")
    )

    title.pack(pady=30)

    info = ctk.CTkLabel(
        main_frame,
        text="""
Available Commands:

• play music
• open chrome
• open vscode
• open calculator
• open youtube
• take screenshot
• who is ...
• tell time
• tell joke
• hey nova
        """,
        font=("Arial", 22),
        justify="left"
    )

    info.pack(pady=30)

# ---------------- ANALYTICS PAGE ----------------

def show_analytics():

    clear_main()

    title = ctk.CTkLabel(
        main_frame,
        text="AI ANALYTICS",
        font=("Arial", 40, "bold")
    )

    title.pack(pady=30)

    analytics1 = DashboardCard(
        main_frame,
        "Commands Used",
        "128"
    )

    analytics1.pack(pady=20)

    analytics2 = DashboardCard(
        main_frame,
        "Voice Accuracy",
        "92%"
    )

    analytics2.pack(pady=20)

    analytics3 = DashboardCard(
        main_frame,
        "System Status",
        "OPTIMIZED"
    )

    analytics3.pack(pady=20)

# ---------------- SETTINGS PAGE ----------------

def show_settings():

    clear_main()

    title = ctk.CTkLabel(
        main_frame,
        text="SETTINGS",
        font=("Arial", 40, "bold")
    )

    title.pack(pady=30)

    theme_switch = ctk.CTkSwitch(
        main_frame,
        text="Dark Mode"
    )

    theme_switch.select()

    theme_switch.pack(pady=20)

    voice_switch = ctk.CTkSwitch(
        main_frame,
        text="Voice Response"
    )

    voice_switch.select()

    voice_switch.pack(pady=20)

    memory_switch = ctk.CTkSwitch(
        main_frame,
        text="Enable Memory"
    )

    memory_switch.select()

    memory_switch.pack(pady=20)

# ---------------- RUN ASSISTANT ----------------

def assistant_thread():

    status.configure(text="Listening...")

    run_assistant()

    status.configure(text="AI READY")

def start_assistant():

    threading.Thread(
        target=assistant_thread,
        daemon=True
    ).start()

# ---------------- SIDEBAR BUTTONS ----------------

dashboard_btn = ctk.CTkButton(
    sidebar,
    text="Dashboard",
    height=50,
    corner_radius=15,
    fg_color=ACCENT,
    command=show_dashboard
)

dashboard_btn.pack(pady=15, padx=20, fill="x")

assistant_btn = ctk.CTkButton(
    sidebar,
    text="Assistant",
    height=50,
    corner_radius=15,
    fg_color=ACCENT,
    command=show_assistant
)

assistant_btn.pack(pady=15, padx=20, fill="x")

analytics_btn = ctk.CTkButton(
    sidebar,
    text="Analytics",
    height=50,
    corner_radius=15,
    fg_color=ACCENT,
    command=show_analytics
)

analytics_btn.pack(pady=15, padx=20, fill="x")

settings_btn = ctk.CTkButton(
    sidebar,
    text="Settings",
    height=50,
    corner_radius=15,
    fg_color=ACCENT,
    command=show_settings
)

settings_btn.pack(pady=15, padx=20, fill="x")

# ---------------- DEFAULT PAGE ----------------

show_dashboard()

# ---------------- RUN APP ----------------

app.mainloop()
import speech_recognition as sr
import pyttsx3
import pywhatkit
import pyjokes
import wikipedia
import pyautogui
import webbrowser
import os

from datetime import datetime

# ---------------- ENGINE ----------------

engine = pyttsx3.init()

voices = engine.getProperty('voices')

engine.setProperty('voice', voices[1].id)

engine.setProperty('rate', 170)

# ---------------- SPEAK ----------------

def speak(text):

    print("Assistant:", text)

    engine.say(text)

    engine.runAndWait()

# ---------------- MEMORY ----------------

def remember(data):

    with open("memory.txt", "a") as file:

        file.write(data + "\n")

# ---------------- TAKE COMMAND ----------------

def take_command():

    listener = sr.Recognizer()

    command = ""

    try:

        with sr.Microphone() as source:

            print("🎤 Listening...")

            listener.energy_threshold = 300

            listener.pause_threshold = 1

            listener.adjust_for_ambient_noise(
                source,
                duration=1
            )

            voice = listener.listen(
                source,
                timeout=None,
                phrase_time_limit=10
            )

            print("Recognizing...")

            command = listener.recognize_google(
                voice,
                language="en-IN"
            )

            command = command.lower()

            print("You said:", command)

    except sr.UnknownValueError:

        print("Could not understand audio")

    except sr.RequestError:

        print("Internet error")

    except Exception as e:

        print("Error:", e)

    return command

# ---------------- ASSISTANT ----------------

def run_assistant():

    while True:

        command = take_command()

        if command == "":
            continue

        # hello
        if "hello" in command:

            speak("Hello Kirti")

        # wake word
        elif "hey nova" in command:

            speak("Yes Kirti")

        # play music
        elif "play" in command:

            song = command.replace("play", "")

            speak("Playing " + song)

            pywhatkit.playonyt(song)

        # time
        elif "time" in command:

            current_time = datetime.now().strftime(
                "%I:%M %p"
            )

            speak(
                "Current time is " + current_time
            )

        # youtube
        elif "open youtube" in command:

            speak("Opening YouTube")

            webbrowser.open(
                "https://youtube.com"
            )

        # google
        elif "open google" in command:

            speak("Opening Google")

            webbrowser.open(
                "https://google.com"
            )

        # chrome
        elif "open chrome" in command:

            speak("Opening Chrome")

            os.startfile(
                "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
            )

        # vscode
        elif "open vscode" in command:

            speak(
                "Opening Visual Studio Code"
            )

            os.startfile(
                "C:\\Users\\hp\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
            )

        # calculator
        elif "open calculator" in command:

            speak("Opening Calculator")

            os.system("calc")

        # screenshot
        elif "take screenshot" in command:

            image = pyautogui.screenshot()

            image.save("screenshot.png")

            speak("Screenshot saved")

        # joke
        elif "joke" in command:

            joke = pyjokes.get_joke()

            speak(joke)

        # wikipedia
        elif "who is" in command:

            try:

                person = command.replace(
                    "who is",
                    ""
                )

                info = wikipedia.summary(
                    person,
                    2
                )

                speak(info)

            except:

                speak(
                    "Could not find information"
                )

        # memory
        elif "remember this" in command:

            data = command.replace(
                "remember this",
                ""
            )

            remember(data)

            speak(
                "I will remember that"
            )

        # stop assistant
        elif "stop" in command:

            speak("Goodbye")

            break

        # unknown
        else:

            speak(
                "I did not understand"
            )
import pyttsx3
import speech_recognition as sr
import pyautogui
import keyboard
import datetime
import time
import os

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def listen_for_wake_up_command():
    recognizer = sr.Recognizer()
    microphone = sr.Microphone()

    with microphone as source:
        try:
            print("Listening for wake-up command...")
            recognizer.adjust_for_ambient_noise(source)
            audio = recognizer.listen(source)

            command = recognizer.recognize_google(audio)
            if "hello" in command.lower():
                print("Wake-up command received.")
                speak("Waking up.")
                return True
            else:
                print("Invalid command.")
                return False
        except sr.UnknownValueError:
            print("Could not understand audio")
            return False
        except sr.RequestError as e:
            print("Error fetching results; {0}".format(e))
            return False
        except Exception as e:
            print("Error:", e)
            return False

def listen_for_instructions():
    recognizer = sr.Recognizer()
    microphone = sr.Microphone()

    with microphone as source:
        try:
            print("Listening for instructions...")
            recognizer.adjust_for_ambient_noise(source)
            audio = recognizer.listen(source, timeout=2)  # Set timeout to 5 seconds

            instruction = recognizer.recognize_google(audio)
            print("Instruction received:", instruction)
            execute_instruction(instruction)
        except sr.WaitTimeoutError:
            print("Listening timeout reached. No instruction received.")
        except sr.UnknownValueError:
            print("Could not understand audio")
        except sr.RequestError as e:
            print("Error fetching results; {0}".format(e))
        except Exception as e:
            print("Error:", e)

def execute_instruction(instruction):
    if "hello" in instruction.lower():
        current_time = datetime.datetime.now()
        hour = current_time.hour

        if 5 <= hour < 12:
            speak("Good morning!")
        elif 12 <= hour < 18:
            speak("Good afternoon!")
        else:
            speak("Good evening!")

    elif "switch tab" in instruction:
        pyautogui.keyDown('ctrl')
        pyautogui.press('tab')
        pyautogui.keyUp('ctrl')
    elif "go to" in instruction:
        app_name = instruction.split("go to ")[1]
        open_application(app_name)
    elif "scroll down" in instruction:
        pyautogui.scroll(-100)  # Adjust scrolling distance as needed
    elif "scroll up" in instruction:
        pyautogui.scroll(100)   # Adjust scrolling distance as needed
    elif "exit" in instruction:
        exit()

def open_application(app_name):
    # Map application names to executable paths (modify as needed)
    app_paths = {
        "notepad": "notepad.exe",
        "calculator": "calc.exe",
        "browser": "C:/Program Files/Google/Chrome/Application/chrome.exe",
        "whatsapp":"whatsapp.exe"
        # Add more applications as needed
    }

    if app_name in app_paths:
        app_path = app_paths[app_name]
        os.startfile(app_path)
        os.startfile(app_paths)
    else:
        speak(f"Application {app_name} not found.")

def main():
    speak("Starting voice interface. Sleeping.")
    while True:
        if listen_for_wake_up_command():
            speak("Listening for instructions.")
            while True:
                listen_for_instructions()

if __name__ == "__main__":
    main()

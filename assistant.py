import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import pywhatkit
import os

# Initialize voice engine (Mac uses NSSpeechSynthesizer)
engine = pyttsx3.init()
engine.setProperty('rate', 170)

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()    
def take_command():
    listener = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        listener.adjust_for_ambient_noise(source)
        audio = listener.listen(source)

    try:
        command = listener.recognize_google(audio)
        command = command.lower()
        print("You:", command)
    except:
        command = ""
    return command

def run_assistant():
    command = take_command()

    if "time" in command:
        time = datetime.datetime.now().strftime('%I:%M %p')
        speak(f"The time is {time}")

    elif "who is" in command:
        person = command.replace("who is", "")
        info = wikipedia.summary(person, 2)
        speak(info)

    elif "play" in command:
        song = command.replace("play", "")
        speak(f"Playing {song}")
        pywhatkit.playonyt(song)

    # Mac-specific commands
    elif "open safari" in command:
        os.system("open -a Safari")

    elif "open chrome" in command:
        os.system("open -a 'Google Chrome'")

    elif "open vscode" in command:
        os.system("open -a 'Visual Studio Code'")

    elif "open finder" in command:
        os.system("open ~")

    elif "shutdown" in command:
        speak("Shutting down your Mac")
        os.system("sudo shutdown -h now")

    elif "exit" in command or "stop" in command:
        speak("Goodbye!")
        exit()

    else:
        speak("Sorry, I didn't understand that.")

# Start assistant
speak("Hello! I am your Mac assistant. How can I help you?")

while True:
    run_assistant()
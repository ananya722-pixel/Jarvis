import re
import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
recognizer = sr.Recognizer()
engine = pyttsx3.init()
def speak(text):
    engine.say(text)
    engine.runAndWait()
def processCommand(c):
    command = c.lower().strip()
    if "open google" in command:
        print("Opening Google...")
        webbrowser.open("https://www.google.com")
    elif "open youtube" in command:
        print("Opening YouTube...")
        webbrowser.open("https://www.youtube.com")
    elif "open facebook" in command:
        print("Opening Facebook...")
        webbrowser.open("https://www.facebook.com")
    elif "open instagram" in command:
        print("Opening Instagram...")
        webbrowser.open("https://www.instagram.com")
    elif "open twitter" in command:
        print("Opening Twitter...")
        webbrowser.open("https://www.twitter.com")
    elif "open gmail" in command:
        print("Opening Gmail...")
        webbrowser.open("https://mail.google.com")
    elif "open spotify" in command:
        print("Opening Spotify...")
        webbrowser.open("https://www.spotify.com")
    elif command.startswith("play "):
        song = command[5:].strip()
        if song.startswith("music "):
            song = song[6:].strip()
        if not song:
            speak("Which song should I play?")
            return
        link = next(
            (url for title, url in musiclibrary.music.items() if title.lower() == song),
            None,
        )
        if link:
            print(f"Playing {song}...")
            speak(f"Playing {song}...")
            webbrowser.open(link)
        else:
            speak(f"Sorry, I don't have a song named {song}.")
    else:
        print(f"Unknown command: {c}")
        speak("Sorry, I didn't understand that command.")

if __name__=="__main__":
    speak("Initializing Jarvis.......")
    #listen for the wake word jarvis 
while True:
    r=sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("Adjusting for background noise...")
            recognizer.adjust_for_ambient_noise(source, duration=1)

            print("Listening.......")
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
        print("Recognizing....")
        #recognize speech using google
        word = r.recognize_google(audio)
        print(f"Google recognized: {word}")
        if re.search(r"\bjarvis\b", word, re.IGNORECASE):
            speak("Yes Sir, How can I help you?")
            command = re.sub(r"^.*?\bjarvis\b", "", word, count=1, flags=re.IGNORECASE)
            if not command.strip(" ,.!?"):
                with sr.Microphone() as source:
                    print("Jarvis Active; listening for a command...")
                    audio = r.listen(source, timeout=5, phrase_time_limit=10)
                    command = r.recognize_google(audio)
            command = re.sub(r"\bjarvis\b", "", command, flags=re.IGNORECASE).strip(" ,.!?")
            print(f"Command recognized: {command}")
            processCommand(command)
    except sr.WaitTimeoutError:
        print("No speech detected. Listening again...")
       
    except sr.UnknownValueError:
        print("Google Speech Recognition could not understand audio")
    except sr.RequestError as e:
        print("Could not request results from Google Speech Recognition service; {0}".format(e))

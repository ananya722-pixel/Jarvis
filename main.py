import speech_recognition as sr
import webbrowser
import pyttsx3
recognizer = sr.Recognizer()
engine = pyttsx3.init()
def speak(text):
    engine.say(text)
    engine.runAndWait()


if __name__=="__main__":
    speak("Initializing Jarvis.......")
    #listen for the wake word jarvis 
while True:
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening.......")
        audio = r.listen(source, timeout =2, phrase_time_limit = 1)
    print("Recognizing....")
    #recognize speech using google 
    try:
        command = r.recognize_google(audio)
        if (command.lower() == "jarvis"):
            speak("Yes Sir, How can I help you?")
        with sr.Microphone() as source:
                print("Jarvis Active")
                audio = r.listen(source)
                command = r.recognize_google(audio)
      
       
    except sr.UnknownValueError:
        print("Google Speech Recognition could not understand audio")
    except Exception as e:
        print("Could not request results from Google Speech Recognition service; {0}".format(e))

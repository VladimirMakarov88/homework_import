import pyttsx3

def sound_keeper(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
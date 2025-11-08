def speak(command):
    engine.say(command)
    engine.runAndWait()

speak("I will speak this text")
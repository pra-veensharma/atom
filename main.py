import pyttsx3
import speech_recognition as sr
import random
import webbrowser
import datetime
from plyer import notification
import pyautogui
import wikipedia



engine = pyttsx3.init()
voices = engine.getProperty('voices')       # getting details of voice
engine.setProperty('voice', voices[0].id) 
engine.setProperty('rate', 170) 
# engine.say("i will speak this text")

def speak(audio):
    engine.say(audio)
    engine.runAndWait()



def command():
    content = ""
    while content =="":
        # obtain audio from the microphone    
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("Say something!")
            audio = r.listen(source)   

        # recognize speech using Google Speech Recognition
        try:
            content = r.recognize_google(audio, language='en-in')
            print("You said......." + content)
        except Exception as e:
            print("please try again...") 

    return content

def main_process():
    while True:
        request = command().lower()
        if "hello" in request:
            speak("welcome, How can i help you")
        elif "play music" in request:
            speak("playing music")
            song = random.randint(1,3)  
            if song == 1: 
                webbrowser.open("https://youtu.be/fWQpb6T89d4")
            elif song == 2:
                webbrowser.open("https://youtu.be/pAStbPt8uK4")
            elif song ==3:
                webbrowser.open("https://youtu.be/A5pSnIwbpaM")
        elif "say time" in request:    
            now_time = datetime.datetime.now().strftime("%H:%M")
            speak("current time is " +str(now_time))
            print("current time is " +str(now_time))
        elif "say date" in request:    
            now_time = datetime.datetime.now().strftime("%d:%m")
            speak("current date is " +str(now_time))
            print("current date is " +str(now_time)) 
        elif "new task" in request:
            task = request.replace("new task", "")
            task = task.strip()
            if task != "":
                speak("Adding task : "+ task)
                with open ("todo.txt", "a") as file:
                    file.write(task + "\n")  
        elif "speak task" in request:
            with open ("todo.txt", "r") as file:
                speak("work we have to do today us :" + file.read())
        elif "today work" in request:
            with open ("todo.txt", "r") as file:
                tasks = file.read()
            notification.notify(
                title = "today's work",
                message = tasks,
                timeout=10  #  Keeps it visible longer
            )
        elif"open youtube" in request:
            webbrowser.open("www.youtube.com")
        elif"open youtube" in request:
            webbrowser.open("https://chat.openai.com/")
        elif"open youtube" in request:
            webbrowser.open("https://gemini.google.com/")                       
        elif "open" in request:
            query = request.replace("open", "")
            pyautogui.press("super")
            pyautogui.typewrite(query)
            pyautogui.sleep(2)
            pyautogui.press("enter") 
        elif "wikipedia" in request:
            request = request.replace("atom", "")
            request = request.replace("search wikipedia", "")
            result = wikipedia.summary(request, sentences=2)
            print(result)
            speak(result)
        elif "search google" in request:
            request = request.replace("atom", "")
            request = request.replace("search google", "")
            webbrowser.open("https://www.google.com/search?q="+request)

                 
main_process()
import speech_recognition as sr
import pyttsx3
import re

# Initialize text-to-speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 170)  # Adjust speaking speed

def speak(text):
    """Function to speak output"""
    engine.say(text)
    engine.runAndWait()

def recognize_speech():
    """Function to recognize voice input"""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)  # Adjust for background noise
        try:
            audio = recognizer.listen(source)
            text = recognizer.recognize_google(audio)
            print(f"You said: {text}")
            return text.lower()
        except sr.UnknownValueError:
            speak("Sorry, I didn't understand that. Please try again.")
            return None
        except sr.RequestError:
            speak("Network error. Please check your connection.")
            return None

def calculate(expression):
    """Function to evaluate the mathematical expression"""
    try:
        # Convert words to symbols
        expression = expression.replace("plus", "+").replace("minus", "-")
        expression = expression.replace("by", "/").replace("divided by", "/")
        expression = expression.replace("into", "*").replace("into", "*")

        # Keep only valid characters (digits and operators)
        expression = re.sub(r'[^0-9+\-*/().]', '', expression)

        # Evaluate the mathematical expression
        result = eval(expression)
        speak(f"The result is {result}")
        print(f"Result: {result}")
    except Exception as e:
        speak("Error in calculation.")
        print("Calculation Error:", e)

# Main program loop
if __name__ == "__main__":
    speak("Welcome to the voice calculator. Say your calculation.")
    while True:
        command = recognize_speech()
        if command:
            if "exit" in command or "stop" in command:
                speak("Goodbye!")
                break
            calculate(command)
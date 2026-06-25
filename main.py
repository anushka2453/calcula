import speech_recognition as sr
import pyttsx3
import re

# Text to Speech
engine = pyttsx3.init()

def speak(text):
    print(f"[Bot]: {text}")
    engine.say(text)
    engine.runAndWait()

# Convert spoken number words to digits
def words_to_numbers(text):
    number_words = {
        "zero": "0", "one": "1", "two": "2", "three": "3", "four": "4",
        "five": "5", "six": "6", "seven": "7", "eight": "8", "nine": "9",
        "ten": "10", "eleven": "11", "twelve": "12", "thirteen": "13",
        "fourteen": "14", "fifteen": "15", "sixteen": "16", "seventeen": "17",
        "eighteen": "18", "nineteen": "19", "twenty": "20", "thirty": "30",
        "forty": "40", "fifty": "50", "sixty": "60", "seventy": "70",
        "eighty": "80", "ninety": "90", "hundred": "100"
    }
    words = text.split()
    result = []
    for word in words:
        result.append(number_words.get(word, word))
    return " ".join(result)

# Voice Recognition
def recognize_speech():
    recognizer = sr.Recognizer()
    recognizer.energy_threshold = 300        # FIX: avoids triggering on silence
    recognizer.dynamic_energy_threshold = True

    try:
        with sr.Microphone() as source:
            print("\nListening... (speak now)")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            # FIX: timeout=5 stops waiting after 5s silence, phrase_time_limit caps recording
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)

        text = recognizer.recognize_google(audio)
        print(f"[You]: {text}")
        return text.lower()

    except sr.WaitTimeoutError:
        print("[Info]: No speech detected, try again.")
        return None

    except sr.UnknownValueError:
        speak("Sorry, I didn't understand. Please try again.")
        return None

    except sr.RequestError:
        speak("Please check your internet connection.")
        return None

    except Exception as e:
        print(f"[Error]: {e}")
        speak("Microphone error.")
        return None

# Calculation
def calculate(expression):
    try:
        expression = expression.lower().strip()

        # FIX: Convert number words to digits first
        expression = words_to_numbers(expression)

        # Replace operator words with symbols
        expression = expression.replace("plus", "+")
        expression = expression.replace("add", "+")
        expression = expression.replace("minus", "-")
        expression = expression.replace("subtract", "-")
        expression = expression.replace("times", "*")
        expression = expression.replace("multiply", "*")
        expression = expression.replace("multiplied by", "*")
        expression = expression.replace("into", "*")
        expression = expression.replace("divided by", "/")
        expression = expression.replace("divide by", "/")
        expression = expression.replace("by", "/")  # "10 by 2" → "10 / 2"

        # FIX: Remove only truly unwanted characters (keep spaces for now)
        expression = re.sub(r'[^0-9+\-*/().\s]', '', expression)
        expression = expression.strip()

        if not expression:
            speak("I couldn't find a valid math expression. Please try again.")
            return

        result = eval(expression)

        # Show clean result (no trailing .0 for whole numbers)
        if isinstance(result, float) and result.is_integer():
            result = int(result)

        print(f"[Result]: {result}")
        speak(f"The answer is {result}")

    except ZeroDivisionError:
        speak("Cannot divide by zero.")
    except Exception:
        speak("I could not calculate that. Please say something like: five plus three.")

# Main Program
def main():
    speak("Voice calculator started. Say a math expression or say stop to exit.")

    while True:
        command = recognize_speech()

        if command is None:
            continue  # FIX: skip silently instead of crashing or mis-calculating

        # FIX: Check exit BEFORE passing to calculate
        if any(word in command for word in ["exit", "stop", "quit", "bye"]):
            speak("Goodbye!")
            break

        calculate(command)

if __name__ == "__main__":
    main()
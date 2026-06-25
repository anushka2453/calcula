import speech_recognition as sr

r = sr.Recognizer()
r.energy_threshold = 50
r.dynamic_energy_threshold = True

with sr.Microphone() as source:
    print("Adjusting for background noise... please wait.")
    r.adjust_for_ambient_noise(source, duration=1)
    print("Speak now...")
    try:
        audio = r.listen(source, timeout=10, phrase_time_limit=8)
    except sr.WaitTimeoutError:
        print("No speech detected within 5 seconds.")
        exit()

try:
    text = r.recognize_google(audio)
    print("You said:", text)
except sr.UnknownValueError:
    print("Could not understand the audio.")
except sr.RequestError as e:
    print("Google API error:", e)
except Exception as e:
    print("Unexpected error:", e)
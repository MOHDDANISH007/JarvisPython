import pyttsx3
import speech_recognition as sr
import webbrowser

# Initialize text-to-speech engine
engine = pyttsx3.init()
srInstance = sr.Recognizer()

def speak(text):
    """Convert text to speech"""
    engine.say(text)
    engine.runAndWait()

# Dictionary of commands and websites
sites = {
    "youtube": "https://www.youtube.com/",
    "google": "https://www.google.com/",
    "facebook": "https://www.facebook.com/",
    "instagram": "https://www.instagram.com/",
    "twitter": "https://twitter.com/",
    "linkedin": "https://www.linkedin.com/",
    "github": "https://github.com/",
    "stackoverflow": "https://stackoverflow.com/",
    "netflix": "https://www.netflix.com/",
    "amazon prime": "https://www.primevideo.com/",
    "disney plus": "https://www.disneyplus.com/",
    "hulu": "https://www.hulu.com/",
    "youtube music": "https://music.youtube.com/",
    "spotify": "https://open.spotify.com/",
    "apple music": "https://music.apple.com/",
    "amazon music": "https://music.amazon.com/",
    "google maps": "https://maps.google.com/",
    "google photos": "https://photos.google.com/",
    "google drive": "https://drive.google.com/",
    "google calendar": "https://calendar.google.com/",
    "google classroom": "https://classroom.google.com/",
    "google docs": "https://docs.google.com/",
    "google sheets": "https://sheets.google.com/",
    "google slides": "https://slides.google.com/",
    "google keep": "https://keep.google.com/",
    "google translate": "https://translate.google.com/",
    "google news": "https://news.google.com/",
}

if __name__ == '__main__':
    speak("Initializing Jarvis....")

    while True:
        with sr.Microphone() as source:
            print("Listening...")
            audio = srInstance.listen(source)
            command = srInstance.recognize_google(audio)
            print(f"You said: {command}")
            if command.lower() == "jarvis":
                speak("Ya")

            try:
                text = srInstance.recognize_google(audio)
                print(f"You said: {text}")

                # Check if the spoken command matches any site
                for site in sites:
                    if f"open {site}" in text.lower():
                        webbrowser.open(sites[site])
                        speak(f"Opening {site}")
                        break

                if "exit" in text.lower() or "quit" in text.lower():
                    speak("Goodbye!")
                    break

            except Exception as e:
                print("Exception:", str(e))

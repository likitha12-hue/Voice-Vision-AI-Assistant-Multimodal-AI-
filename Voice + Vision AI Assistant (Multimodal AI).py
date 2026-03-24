from google import genai
import speech_recognition as sr
import pyttsx3
import cv2
from PIL import Image

# 🎤 Speech Recognition
recognizer = sr.Recognizer()

# 🔊 Text-to-Speech
engine = pyttsx3.init()


def speak(text):
    print("AI:", text)
    engine.say(text)
    engine.runAndWait()


def listen():
    with sr.Microphone() as source:
        print("🎤 Speak your question...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print("You said:", text)
        return text.lower()
    except:
        print("Could not understand audio")
        return None


# 📸 Capture Image from Webcam
def capture_image():
    cam = cv2.VideoCapture(0)
    ret, frame = cam.read()

    if ret:
        file_path = "captured.jpg"
        cv2.imwrite(file_path, frame)
        print("📸 Image captured")
    else:
        file_path = None
        print("Failed to capture image")

    cam.release()
    cv2.destroyAllWindows()
    return file_path


# 🔐 YOUR ORIGINAL GEMINI LOGIC (UNCHANGED)
client = genai.Client(api_key="AIzaSyDZiammPjHgYCR8CLrPHEVb6G2725tnQfE")

# 🎯 Main Flow
voice_input = listen()

if voice_input:

    # 👉 Check for camera question
    if "what do you see" in voice_input:
        image_path = capture_image()

        if image_path:
            img = Image.open(image_path)

            response = client.models.generate_content(
                model="gemini-3-flash-preview",
                contents=["What is in this image?", img]  # 👈 same API logic, just added image
            )

            print(response.text)
            speak(response.text)

    else:
        # 👉 Normal question flow (unchanged)
        response = client.models.generate_content(
            model="gemini-3-flash-preview",
            contents=voice_input
        )

        print(response.text)
        speak(response.text)
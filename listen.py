import threading
import queue
import speech_recognition as sr
import pyttsx3
import time

# ========== GLOBAL QUEUE ==========
text_queue = queue.Queue()
stop_listening = None

# ========== CALLBACK ==========
def callback(recognizer, audio):
    global text_queue
    try:
        # Try recognizing speech with Google
        text = recognizer.recognize_google(audio, language='en-IN')  # or 'en-US'
        if text.strip():
            print("Recognized:", text)
            text_queue.put(text)
        else:
            print("Empty recognition result (silence or noise).")
    except sr.UnknownValueError:
        print("Could not understand audio.")
    except sr.RequestError as e:
        print(f"API Error: {e}")
    except Exception as e:
        print(f"Error in callback: {e}")

# ========== LISTENER THREAD ==========
def listen_worker():
    global stop_listening
    recognizer = sr.Recognizer()
    mic = sr.Microphone()

    # Optional: show microphone info
    print("Mic Info:", mic)
    print("Calibrating for ambient noise... please stay quiet.")
    with mic as source:
        recognizer.adjust_for_ambient_noise(source, duration=2)
    print(f"Ambient noise threshold set to: {recognizer.energy_threshold:.2f}")

    recognizer.dynamic_energy_threshold = True

    print("Listening continuously...")
    stop_listening = recognizer.listen_in_background(
        mic, callback, phrase_time_limit=8
    )

    # Keep thread alive
    while True:
        time.sleep(0.1)

# ========== SPEAKER THREAD ==========

def speak_worker():
    global text_queue
    def say_text(text: str):
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        engine.setProperty('voice', voices[0].id)
        engine.setProperty('rate', 175)
        engine.say(text)
        engine.runAndWait()
        engine.stop()

    while True:
        text = text_queue.get()
        try:
            say_text(text)
        except Exception as e:
            print(f"TTS error: {e}")
        text_queue.task_done()

# ========== MAIN ==========
if __name__ == "__main__":
    listener_thread = threading.Thread(target=listen_worker, daemon=True)
    speaker_thread = threading.Thread(target=speak_worker, daemon=True)
    speaker_thread.start()
    listener_thread.start()

    try:
        while True:
            time.sleep(0)
    except KeyboardInterrupt:
        print("\nStopping...")
        if stop_listening:
            stop_listening(wait_for_stop=False)

    text_queue.put(None)
    text_queue.join()

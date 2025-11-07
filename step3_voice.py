import tempfile, sounddevice as sd, soundfile as sf
from step2_llm import ask_llm_and_execute
import whisper
import pyttsx3
import os

SAMPLE_RATE = 16000
DURATION = 5  # seconds to record; replace with VAD for production

def record_audio(seconds=DURATION, samplerate=SAMPLE_RATE):
    print("Recording... speak now.")
    audio = sd.rec(int(seconds * samplerate), samplerate=samplerate, channels=1)
    sd.wait()
    tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
    sf.write(tmp.name, audio, samplerate)
    return tmp.name

_whisper_model = None
def transcribe_with_whisper(wav_path, model_name="small"):
    global _whisper_model
    if _whisper_model is None:
        _whisper_model = whisper.load_model(model_name)
    result = _whisper_model.transcribe(wav_path)
    return result["text"]

_tts_engine = None
def speak_text(text):
    global _tts_engine
    if _tts_engine is None:
        _tts_engine = pyttsx3.init()
    _tts_engine.say(text)
    _tts_engine.runAndWait()

if __name__ == "__main__":
    print("Jarvis step3 — press Enter to record (type 'quit' to exit)")
    while True:
        cmd = input("> ")
        if cmd in ("quit","exit"):
            break
        wav = record_audio(seconds=DURATION)
        text = transcribe_with_whisper(wav)
        print("You said:", text)
        reply, result = ask_llm_and_execute(text)
        print("Jarvis:", reply)
        if reply:
            speak_text(reply)

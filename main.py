from transcription.speech_to_text import speech_to_text
from pathlib import Path

if __name__ == "__main__":
    # Chemin basé sur le fichier main.py
    base_dir = Path(__file__).resolve().parent

    audio_path = base_dir / "audios" / "Enregistrement.m4a"

    text = speech_to_text(str(audio_path), language="fr")
    print(text)
import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

audio_path = "../audios/Enregistrement.m4a"

def speech_to_text(audio_path,language="fr"):
    client = Groq(api_key=os.environ['GROQ_API_KEY'])
    # Open the audio file
    with open(audio_path, "rb") as file:
        # Create a transcription of the audio file
        transcription = client.audio.transcriptions.create(
        file=file, # Required audio file
        model="whisper-large-v3-turbo", # Required model to use for transcription
        prompt="Extrait le texte de l'audio de la manière la plus factuelle possible",  # Optional
        response_format="verbose_json",  # Optional
        timestamp_granularities = ["word", "segment"], # Optional (must set response_format to "json" to use and can specify "word", "segment" (default), or both)
        language=language,  # Optional
        temperature=0.0  # Optional
        )
        # To print only the transcription text, you'd use print(transcription.text) (here we're printing the entire transcription object to access timestamps)
        return(transcription.text)
    

if __name__=="__main__":
    pass
    
from utils.audio_processor import process_input
from core.transcriber import transcribe_all
from dotenv import load_dotenv
load_dotenv(".env")

source = "https://www.youtube.com/watch?v=vFP1mgZ_LEY"
language = "english"

chunk = process_input(source)
transcript = transcribe_all(chunk , language)
print("\n=== TRANSCRIPT ===\n")
print(transcript)
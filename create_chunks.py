import whisper
import json
import os

model = whisper.load_model("large-v2")
audios = os.listdir("audios")
for audio in audios:
    print(audio)
    result = model.transcribe(audio = "audios/1_Jupyter Notebook.mp3",language="en", task="translate",
                            word_timestamps=False)
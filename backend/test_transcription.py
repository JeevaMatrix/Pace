import whisper
import soundfile as sf
import numpy as np

model = whisper.load_model(
    "base"
)

audio, sr = sf.read(
    "recordings/sample.wav"
)

audio = audio.astype(
    np.float32
)

result = model.transcribe(
    audio
)

print(
    result["text"]
)
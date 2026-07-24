from speech.process_audio import (
    process_audio
)

results = process_audio(
    "recordings/sample.wav"
)

print(
    "\nSUMMARY\n"
)

print(
    results["summary"]
)

print(
    "\nTASKS\n"
)

print(
    results["tasks"]
)
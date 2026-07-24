#To return transcript text after reading the file
def load_transcript(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        transcript = file.read()
    return transcript
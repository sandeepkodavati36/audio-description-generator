from gtts import gTTS
import os

def generate_speech(text, lang='en', output_path=None):
    """
    Generate speech from text using gTTS.
    """
    if output_path is None:
        output_path = f"speech_{hash(text)}.mp3"
    
    tts = gTTS(text=text, lang=lang, slow=False)
    tts.save(output_path)
    return output_path

def generate_speech_batch(texts, lang='en', output_dir='audio'):
    """
    Generate speech for list of texts.
    Returns list of audio file paths.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    audio_files = []
    for i, text in enumerate(texts):
        output_path = os.path.join(output_dir, f"speech_{i}.mp3")
        generate_speech(text, lang, output_path)
        audio_files.append(output_path)
    
    return audio_files
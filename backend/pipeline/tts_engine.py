from gtts import gTTS
import os

LANG_CODE_MAP = {
    'tamil': 'ta',
    'telugu': 'te',
    'hindi': 'hi',
    'kannada': 'kn',
    'malayalam': 'ml',
    'bengali': 'bn',
    'marathi': 'mr',
    'english': 'en',
    'en': 'en',
    'ta': 'ta',
    'te': 'te',
    'hi': 'hi',
    'kn': 'kn',
    'ml': 'ml',
    'bn': 'bn',
    'mr': 'mr'
}

def generate_speech(text, lang='en', output_path=None):
    """
    Generate speech from text using gTTS.
    """
    if output_path is None:
        output_path = f"speech_{hash(text)}.mp3"

    normalized_lang = str(lang).strip().lower()
    lang_code = LANG_CODE_MAP.get(normalized_lang, normalized_lang)
    if lang_code not in LANG_CODE_MAP.values():
        lang_code = 'en'

    try:
        tts = gTTS(text=text, lang=lang_code, slow=False)
        tts.save(output_path)
    except Exception:
        tts = gTTS(text=text, lang='en', slow=False)
        tts.save(output_path)

    return output_path
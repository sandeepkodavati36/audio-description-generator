from googletrans import Translator

LANGUAGES = {
    'en': 'English',
    'es': 'Spanish',
    'fr': 'French',
    'de': 'German',
    'it': 'Italian',
    'pt': 'Portuguese',
    'ru': 'Russian',
    'ja': 'Japanese',
    'zh-cn': 'Chinese',
    'hi': 'Hindi'
}

class TranslatorEngine:
    def __init__(self):
        self.translator = Translator()
    
    def translate_text(self, text, target_lang):
        """
        Translate text to target language.
        """
        try:
            translation = self.translator.translate(text, dest=target_lang)
            return translation.text
        except Exception as e:
            print(f"Translation error: {e}")
            return text
    
    def translate_batch(self, texts, target_lang):
        """
        Translate list of texts.
        """
        return [self.translate_text(text, target_lang) for text in texts]
from deep_translator import GoogleTranslator

class TranslatorEngine:
    def __init__(self):
        pass
    
    def translate_text(self, text, target_lang):
        """
        Translate text to target language.
        """
        try:
            translator = GoogleTranslator(source='en', target=target_lang)
            translation = translator.translate(text)
            return translation
        except Exception as e:
            print(f"Translation error: {e}")
            return text
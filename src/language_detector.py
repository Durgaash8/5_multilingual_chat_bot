from langdetect import detect

class LanguageDetector:
    def detect_language(self, text: str) -> str:   # <-- self yahan hona chahiye
        """
        Detect the language code of the given text.
        Returns ISO code like 'en', 'hi', 'es', 'fr'.
        """
        try:
            return detect(text)
        except:
            return "en"  # fallback

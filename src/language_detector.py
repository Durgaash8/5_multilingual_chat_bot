from langdetect import detect, DetectorFactory

# Make results consistent
DetectorFactory.seed = 0  

class LanguageDetector:
    def __init__(self):
        pass

    def detect(self, text: str) -> str:
        """
        Detect language of input text and return language code (e.g. 'en', 'hi', 'es')
        """
        try:
            return detect(text)
        except Exception:
            return "en"  # default to English if detection fails

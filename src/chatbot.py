import json
from src.language_detector import LanguageDetector
from src.translators import Translator

class ResponseGenerator:
    def __init__(self, intents_file: str):
        # Load intents from JSON
        with open(intents_file, "r", encoding="utf-8") as f:
            self.intents = json.load(f)["intents"]

    def generate(self, text: str) -> str:
        """
        Generate a response in English based on keyword matching.
        """
        text_lower = text.lower()
        for intent in self.intents:
            # Flatten all examples in all languages
            all_examples = []
            for lang_examples in intent["examples"].values():
                all_examples.extend(lang_examples)

            for example in all_examples:
                if example.lower() in text_lower:
                    # Return English response by default
                    return intent["responses"]["en"][0]

        # Default fallback response
        return "I'm not sure how to respond to that."

class MultilingualChatbot:
    def __init__(self, intents_file: str):
        self.detector = LanguageDetector()
        self.translator = Translator()
        self.generator = ResponseGenerator(intents_file=intents_file)
        self.base_lang = "en"

    def get_response(self, user_input: str) -> str:
        # Detect language
        lang = self.detector.detect_language(user_input)

        # Translate to English if needed
        if lang != self.base_lang:
            user_input_en = self.translator.translate(user_input, src_lang=lang, tgt_lang=self.base_lang)
        else:
            user_input_en = user_input

        # Generate response in English
        response_en = self.generator.generate(user_input_en)

        # Translate back to user language if needed
        if lang != self.base_lang:
            response = self.translator.translate(response_en, src_lang=self.base_lang, tgt_lang=lang)
        else:
            response = response_en

        return response

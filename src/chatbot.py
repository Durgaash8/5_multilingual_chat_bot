import json
import os
from langdetect import detect

class MultilingualChatbot:
    def __init__(self, intents_file="data/intents.json"):
        # Load intents.json
        with open(intents_file, "r", encoding="utf-8") as f:
            self.intents = json.load(f)["intents"]

    def get_intent(self, text, lang):
        """
        Match user input with examples from intents.json
        """
        for intent in self.intents:
            examples = intent["examples"].get(lang, [])
            for ex in examples:
                if ex.lower() in text.lower():  # simple matching
                    return intent
        return None

    def get_response(self, text):
        # Detect language
        try:
            lang = detect(text)
        except:
            lang = "en"

        # Match intent
        intent = self.get_intent(text, lang)

        if intent:
            responses = intent["responses"].get(lang, [])
            if responses:
                return responses[0]  # return first response
            else:
                return "Sorry, I don’t have a response in your language yet."
        else:
            return "Sorry, I didn’t understand that."


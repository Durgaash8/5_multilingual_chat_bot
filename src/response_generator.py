import json
import random

class ResponseGenerator:
    def __init__(self, intents_file: str = "data/intents.json"):
        with open(intents_file, "r", encoding="utf-8") as f:
            self.intents = json.load(f)["intents"]

    def generate(self, text: str) -> str:
        """
        Match input text with intents and return a suitable response.
        """
        # Simple matching for now → look for keywords
        for intent in self.intents:
            for pattern in intent["patterns"]:
                if pattern.lower() in text.lower():
                    return random.choice(intent["responses"])
        
        # Fallback response
        return "Sorry, I didn’t understand that. Can you rephrase?"

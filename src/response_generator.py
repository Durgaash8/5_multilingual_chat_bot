import random
import json
import re
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from language_detector import detect
from translate import Translator



class ResponseGenerator:
    def __init__(self, intents_file="data/intents.json", threshold=0.5):
        # Load intents
        with open(intents_file, "r", encoding="utf-8") as f:
            self.intents = json.load(f)["intents"]

        self.threshold = threshold  # minimum similarity score
        self.vectorizer = TfidfVectorizer()
        self.intent_corpus, self.intent_tags = self._prepare_corpus()
        self.tfidf_matrix = self.vectorizer.fit_transform(self.intent_corpus)

    def _preprocess(self, text):
        """Basic text cleaning"""
        text = text.lower()
        text = re.sub(r"[^a-zA-Z0-9\s\u0900-\u097F]", "", text)  # Hindi/Unicode allow
        return text

    def _prepare_corpus(self):
        """Prepare training phrases from intents.json"""
        corpus = []
        tags = []
        for intent in self.intents:
            intent_name = intent["intent"]
            for lang, examples in intent["examples"].items():
                for ex in examples:
                    corpus.append(self._preprocess(ex))
                    tags.append(intent_name)
        return corpus, tags

    def _get_intent(self, text):
        """Find best matching intent using cosine similarity"""
        processed_text = self._preprocess(text)
        vec = self.vectorizer.transform([processed_text])
        similarity_scores = cosine_similarity(vec, self.tfidf_matrix)
        best_idx = np.argmax(similarity_scores)
        best_score = similarity_scores[0][best_idx]

        if best_score >= self.threshold:
            return self.intent_tags[best_idx]
        else:
            return None

    def generate_response(self, user_input):
        # Step 1: Detect user language
        detected_lang = detect(user_input)

        # Step 2: Translate to English for intent matching
        translated_input = Translator(user_input, detected_lang, "en")

        # Step 3: Get best matching intent
        intent_tag = self._get_intent(translated_input)

        # Step 4: Choose response
        if intent_tag:
            for intent in self.intents:
                if intent["intent"] == intent_tag:
                    
                    if detected_lang in intent["responses"]:
                        response = random.choice(intent["responses"][detected_lang])
                    else:
                        response = random.choice(intent["responses"]["en"])
                    break
        else:
            response = "I'm sorry, I didn't quite understand that."

        return response

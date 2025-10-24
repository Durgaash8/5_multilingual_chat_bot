from transformers import M2M100ForConditionalGeneration, M2M100Tokenizer

class Translator:
    def __init__(self):
        model_name = "facebook/m2m100_418M"
        self.tokenizer = M2M100Tokenizer.from_pretrained(model_name)
        self.model = M2M100ForConditionalGeneration.from_pretrained(model_name)

    def translate(self, text: str, src_lang: str, tgt_lang: str) -> str:
        """
        Translate text from src_lang → tgt_lang
        """
        try:
            self.tokenizer.src_lang = src_lang
            encoded = self.tokenizer(text, return_tensors="pt")
            generated_tokens = self.model.generate(
                **encoded,
                forced_bos_token_id=self.tokenizer.get_lang_id(tgt_lang)
            )
            return self.tokenizer.decode(generated_tokens[0], skip_special_tokens=True)
        except Exception as e:
            print(f"[Translation Error] {e}")
            return text  # fallback to original

    def to_english(self, text: str, src_lang: str) -> str:
        """Convert any language text to English"""
        if src_lang == "en":
            return text
        return self.translate(text, src_lang, "en")

    def from_english(self, text: str, tgt_lang: str) -> str:
        """Convert English text to target language"""
        if tgt_lang == "en":
            return text
        return self.translate(text, "en", tgt_lang)

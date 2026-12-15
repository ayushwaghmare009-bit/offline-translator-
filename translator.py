"""Offline Nepali / Sinhala to English translation."""
import os
import re
from pathlib import Path

# Must be set before transformers is imported: blocks all network calls.
os.environ["HF_HUB_OFFLINE"] = "1"

import torch
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

MODEL_DIR = Path(__file__).parent / "model"
LANGUAGES = {"nepali": "npi_Deva", "sinhala": "sin_Sinh", "hindi": "hin_Deva"}
TARGET = "eng_Latn"


# Common words that tell Nepali and Hindi apart (both use Devanagari).
NEPALI_WORDS = set("छ छु छौ छन् हुँ हुन् थियो भयो म मेरो तिम्रो हाम्रो तपाईं र पनि छैन कस्तो के".split())
HINDI_WORDS = set("है हैं हूँ हूं था थी थे मैं मेरा मेरी और में नहीं भी क्या कैसे यह वह से का की".split())
NEPALI_ENDINGS = ("लाई", "हरू", "हरु", "न्छ", "र्छ", "छु", "न्छन्", "र्छन्")


def detect_language(text):
    """Guess the language from the script, then from common words."""
    devanagari = len(re.findall(r"[\u0900-\u097F]", text))
    sinhala = len(re.findall(r"[\u0D80-\u0DFF]", text))
    if devanagari == 0 and sinhala == 0:
        raise ValueError("No Nepali, Sinhala or Hindi text found.")
    if sinhala > devanagari:
        return "sinhala"

    words = re.findall(r"[\u0900-\u0963\u0971-\u097F]+", text)
    nepali = sum(w in NEPALI_WORDS or w.endswith(NEPALI_ENDINGS) for w in words)
    hindi = sum(w in HINDI_WORDS for w in words)
    return "nepali" if nepali > hindi else "hindi"


def split_sentences(line):
    """Split after . ? ! and the Devanagari danda marks."""
    parts = re.split(r"(?<=[.?!\u0964\u0965])\s+", line.strip())
    return [p for p in parts if p]


class Translator:
    def __init__(self):
        if not MODEL_DIR.exists():
            raise FileNotFoundError("Model not found. Run: python download_model.py")
        self.tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR, local_files_only=True)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_DIR, local_files_only=True)
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model.to(self.device).eval()

    def _translate_batch(self, sentences, source_code):
        self.tokenizer.src_lang = source_code
        inputs = self.tokenizer(
            sentences, return_tensors="pt", padding=True,
            truncation=True, max_length=512,
        ).to(self.device)
        with torch.no_grad():
            output = self.model.generate(
                **inputs,
                forced_bos_token_id=self.tokenizer.convert_tokens_to_ids(TARGET),
                max_new_tokens=512,
                num_beams=4,
            )
        return self.tokenizer.batch_decode(output, skip_special_tokens=True)

    def translate(self, text, language="auto"):
        """Return (english_text, language_used). Line breaks are kept."""
        text = text.strip()
        if not text:
            raise ValueError("Please enter some text.")
        if language == "auto":
            language = detect_language(text)
        if language not in LANGUAGES:
            raise ValueError("Language must be auto, nepali or sinhala.")

        result = []
        for line in text.splitlines():
            sentences = split_sentences(line)
            translated = []
            for i in range(0, len(sentences), 8):  # 8 at a time to save memory
                translated += self._translate_batch(sentences[i:i + 8], LANGUAGES[language])
            result.append(" ".join(translated))
        return "\n".join(result), language
"""Run once with internet. Saves the model into ./model for offline use."""
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

MODEL_NAME = "facebook/nllb-200-distilled-600M"
SAVE_DIR = "model"

print("Downloading about 2.5 GB. This can take a while...")
AutoTokenizer.from_pretrained(MODEL_NAME).save_pretrained(SAVE_DIR)
AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME).save_pretrained(SAVE_DIR)
print("Done. You can now go offline.")
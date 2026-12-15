@'
# Sanskriti: Offline Translator

Translates Nepali, Sinhala and Hindi into English on your own computer.
Internet is needed only for setup.

## Features
- Automatic language detection
- Keeps line breaks
- Copy or save the translation as a text file
- Light and dark mode

## Workflow

![Workflow](workflow.png)

## Tech stack
Python, Flask, PyTorch, Hugging Face Transformers, NLLB-200, HTML, CSS, JavaScript

## Setup (Windows)
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    python download_model.py
    python app.py

Then open http://127.0.0.1:5000

## Limitations
- Machine translations can contain mistakes.
- Very short Hindi or Nepali text may be detected wrongly.

## Credits
Idea inspired by an offline translation project from Smart India Hackathon 2025.
Model: facebook/nllb-200-distilled-600M (CC-BY-NC 4.0, non-commercial use only).
'@ | Set-Content README.md -Encoding utf8

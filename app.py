"""Local web app. Open http://127.0.0.1:5000"""
from flask import Flask, jsonify, render_template, request

from translator import Translator

app = Flask(__name__)
print("Loading model, please wait...")
translator = Translator()


@app.get("/")
def home():
    return render_template("index.html")


@app.post("/translate")
def translate():
    data = request.get_json(silent=True) or {}
    text = str(data.get("text", ""))
    if len(text) > 5000:
        return jsonify(error="Please keep text under 5000 characters."), 400
    try:
        english, language = translator.translate(text, data.get("language", "auto"))
    except ValueError as err:
        return jsonify(error=str(err)), 400
    return jsonify(translation=english, language=language)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
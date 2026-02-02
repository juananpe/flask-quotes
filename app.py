#!/usr/bin/env python3
"""
Simple Flask app that returns a random quote from quotes.json on GET /
"""
from flask import Flask
import json
import random
import os
from pathlib import Path

app = Flask(__name__)

DATA_FILE = Path(__file__).parent / "quotes.json"
with DATA_FILE.open("r", encoding="utf-8") as f:
    _QUOTES = json.load(f)

@app.route("/", methods=["GET"])
def get_random_quote():
    quote = random.choice(_QUOTES)
    text = f"{quote.get('q', '').strip()} — {quote.get('a', '').strip()}"
    return text, 200, {'Content-Type': 'text/plain; charset=utf-8'}

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)

# Quotes Flask App

Simple Flask app that returns a random quote from `quotes.json` as plain text in the format `Quote — Author`.

## Quickstart

1. python3 -m venv .venv
2. source .venv/bin/activate
3. pip install -r requirements.txt
4. Run the app (optionally set PORT):

   - PORT=5001 python app.py
   - export PORT=5001 && python app.py

Then request the endpoint:

```bash
curl http://localhost:5000/
```

## Testing

Run `pytest` to execute the simple test included in `tests/`.

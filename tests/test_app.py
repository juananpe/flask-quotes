from app import app


def test_get_random_quote():
    client = app.test_client()
    resp = client.get('/')
    assert resp.status_code == 200
    text = resp.get_data(as_text=True)
    assert isinstance(text, str) and text.strip() != ''
    assert ' — ' in text

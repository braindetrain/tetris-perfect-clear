import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "templates" / "index.html").read_text()


def test_every_image_has_alt_text():
    imgs = re.findall(r"<img\b[^>]*>", HTML)
    assert imgs
    for tag in imgs:
        m = re.search(r'alt="([^"]+)"', tag)
        assert m and m.group(1).strip(), f"Missing alt text: {tag}"


def test_page_has_language_and_one_h1():
    assert 'lang="en"' in HTML
    assert HTML.count("<h1>") == 1


def test_tables_have_headers():
    assert "<th scope=" in HTML
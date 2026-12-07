"""python3 -m pytest tools/quran (or python3 tools/quran/test_build.py)."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_quran_db as b  # noqa: E402


def cases():
    for line in (Path(__file__).resolve().parent / "normalizer_cases.tsv").read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            source, expected = line.split("\t")
            yield source, expected


def test_normalizer_matches_kotlin_cases():
    for source, expected in cases():
        assert b.normalize(source) == expected, (source, b.normalize(source))


def test_words_go_to_their_own_page_even_if_listed_on_the_page_before():
    # quran.com lists 84:25 only in page 589's response, though its words are on page 590 line 1.
    def verse(key, *words):
        return {"verse_key": key, "words": [
            {"position": i + 1, "page_number": page, "line_number": line, "code_v2": f"{key}/{i + 1}"}
            for i, (page, line) in enumerate(words)]}
    pages = {
        1: [verse("1:1", (1, 1), (1, 1)), verse("1:2", (2, 1))],
        2: [verse("1:3", (2, 2))],
    }
    original = b.SOURCES
    with tempfile.TemporaryDirectory() as folder:
        for page, verses in pages.items():
            target = Path(folder) / f"qurancom/pages/{page:03d}.json"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(json.dumps({"verses": verses}))
        b.SOURCES = Path(folder)
        try:
            _, lines = b.load_pages([(1, 1), (1, 2), (1, 3)], pages=2)
        finally:
            b.SOURCES = original
    words = lambda key: [w[2] for w in lines[key]]  # noqa: E731
    assert words((1, 1)) == ["1:1/1", "1:1/2"]
    assert words((2, 1)) == ["1:2/1"]
    assert words((2, 2)) == ["1:3/1"]


if __name__ == "__main__":
    test_normalizer_matches_kotlin_cases()
    test_words_go_to_their_own_page_even_if_listed_on_the_page_before()
    print("ok")

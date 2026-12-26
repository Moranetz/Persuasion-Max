import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from analyze import has_signal


def test_no_known_words_gives_no_score():
    assert not has_signal("The report covers Q3 revenue and costs.")
    assert not has_signal("You are worthless and everyone knows it. Do what I say.")


def test_known_words_still_score():
    assert has_signal("Only 3 copies left. Buy now or miss out forever.")

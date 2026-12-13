"""The hero reviews the player: one Yelp line, shipped verbatim."""

from pathlib import Path

HERO_REVIEW = "★★☆☆☆ Halfway through the boss, he quietly dropped the difficulty to Story, then bragged he'd cleared it 'first try.' Two stars. I did the clearing. He did the bragging."
SAVE_SLOT = Path("/output/entry.txt")
LINE_LIMIT = 199


def sanity_check(review):
    """Boss-fight rules: glyphs first, verdict spoken, sting intact."""
    assert 1 <= len(review) <= LINE_LIMIT, "review overflows the line"
    assert review.startswith("★★☆☆☆"), "rating glyphs open the review"
    assert "Two stars" in review, "spoken verdict must survive"
    assert "difficulty to Story" in review, "the cowardice is the joke"


def ship_it():
    sanity_check(HERO_REVIEW)
    SAVE_SLOT.parent.mkdir(parents=True, exist_ok=True)
    autosave = SAVE_SLOT.with_name(".autosave-entry")
    autosave.write_text(HERO_REVIEW + "\n", encoding="utf-8")
    autosave.replace(SAVE_SLOT)


if __name__ == "__main__":
    ship_it()

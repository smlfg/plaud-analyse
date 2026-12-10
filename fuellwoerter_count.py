from constants import STOPWORDS
from tokenize_fn import tokenize


def fuellwoerter_count(text, wort=None):
    """Absolute Anzahl Füllwörter (STOPWORDS); optional gefiltert auf ein einzelnes Wort (case-sensitive)."""
    woerter = tokenize(text)
    if wort is None:
        return sum(1 for w in woerter if w in STOPWORDS)
    return sum(1 for w in woerter if w == wort)


if __name__ == "__main__":
    t = "ähm das ist ähm halt so nee okay ja halt"
    print("alle fuellwoerter:", fuellwoerter_count(t))
    print("nur ähm:", fuellwoerter_count(t, wort="ähm"))
    print("nur halt:", fuellwoerter_count(t, wort="halt"))
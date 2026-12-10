from collections import Counter

from constants import STOPWORDS
from tokenize_fn import tokenize


def fuellwoerter_top(text, n=15):
    """Top-N Füllwörter (aus STOPWORDS) nach absoluter Häufigkeit; [(wort, count), ...]."""
    woerter = tokenize(text)
    counts = Counter(w for w in woerter if w in STOPWORDS)
    return counts.most_common(n)


if __name__ == "__main__":
    t = "ähm das ist ähm halt so nee okay ja halt halt halt"
    print(fuellwoerter_top(t))
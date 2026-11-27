"""One Word for Your Wi-Fi.

The entry is a single word, printed exactly as-is:

    Ghosting

Why it fits: Wi-Fi ghosts you. One moment you are mid-call, mid-game,
mid-download -- the next the signal is simply gone, no explanation, no
goodbye, and it comes back later acting like nothing happened. It is the
most accurate description of a home network and the funniest one, because
everyone has been left on read by their router.
"""

WORD = "Ghosting"


def validate_word(word: str) -> str:
    """Return the word, enforcing the one-word rule for the entry.

    The competition asks for exactly one word: no spaces, no punctuation,
    and non-empty. Anything else is rejected here instead of printed.
    """
    if not word:
        raise ValueError("word must not be empty")
    if any(ch.isspace() for ch in word):
        raise ValueError("word must be a single word with no spaces")
    if not word.isalpha():
        raise ValueError("word must contain letters only")
    return word


def main() -> None:
    print(validate_word(WORD))


if __name__ == "__main__":
    main()

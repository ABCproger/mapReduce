import re
import unicodedata
from typing import List

_APOSTROPHES = str.maketrans({"’": "'", "ʼ": "'", "‘": "'", "`": "'"})

_LETTER = "a-zа-щьюяєіїґ"
_WORD_RE = re.compile(rf"[{_LETTER}]+(?:'[{_LETTER}]+)*")

VOWELS = frozenset("аеєиіїоуюя" + "aeiou")
NEUTRAL = frozenset("ь")


def tokenize(line: str) -> List[str]:
    text = unicodedata.normalize("NFKC", str(line)).translate(_APOSTROPHES).lower()
    return _WORD_RE.findall(text)


def letters(word: str) -> str:
    return word.replace("'", "")


def count_vowels_consonants(word: str) -> tuple:
    vowels = consonants = 0
    for ch in letters(word):
        if ch in VOWELS:
            vowels += 1
        elif ch not in NEUTRAL:
            consonants += 1
    return vowels, consonants

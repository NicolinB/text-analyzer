#!/usr/bin/env python3
"""
text_analyzer.py
Reads a text file and displays word, sentence, and character statistics.
Author: Barbaros Nicolin
"""

import re
import sys
from collections import Counter

# Common words excluded from frequency analysis
STOP_WORDS = {
    "the", "a", "an", "and", "or", "but", "in", "on", "at", "to",
    "for", "of", "with", "by", "is", "are", "was", "were", "be",
    "been", "have", "has", "had", "do", "does", "did", "will", "would",
    "could", "should", "it", "its", "this", "that", "they", "them",
    "their", "we", "i", "you", "he", "she", "not", "from", "as", "so",
    # Romanian
    "de", "la", "in", "si", "sa", "nu", "se", "cu", "pe", "un", "o",
    "ca", "iar", "este", "sunt", "era", "mai", "dar", "care", "cel",
}


def read_file(path):
    for enc in ["utf-8", "latin-1", "cp1252"]:
        try:
            with open(path, "r", encoding=enc) as f:
                return f.read()
        except (UnicodeDecodeError, FileNotFoundError):
            continue
    print(f"Error: cannot open '{path}'.")
    return None


def analyze(text):
    r = {}

    r["chars_total"]    = len(text)
    r["chars_no_space"] = len(text.replace(" ", "").replace("\n", ""))
    r["lines"]          = text.count("\n") + 1
    r["paragraphs"]     = len([p for p in text.split("\n\n") if p.strip()])

    words = re.findall(r"\b[a-zA-ZăâîșțĂÂÎȘȚ']+\b", text)
    r["words"]          = len(words)
    r["unique_words"]   = len(set(w.lower() for w in words))

    sentences = [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]
    r["sentences"]      = len(sentences)

    if r["sentences"]:
        r["avg_words_sentence"] = round(r["words"] / r["sentences"], 1)
    else:
        r["avg_words_sentence"] = 0

    if words:
        r["avg_word_len"] = round(sum(len(w) for w in words) / len(words), 1)
    else:
        r["avg_word_len"] = 0

    filtered = [w.lower() for w in words
                if w.lower() not in STOP_WORDS and len(w) > 2]
    r["top_words"]  = Counter(filtered).most_common(10)

    letters = [c.lower() for c in text if c.isalpha()]
    r["char_freq"]  = Counter(letters).most_common(8)

    return r


def display(r, path):
    sep = "=" * 52
    print(f"\n{sep}")
    print(f"  Text Analysis: {path}")
    print(sep)

    print(f"\n  {'General':}")
    print(f"    Total characters   : {r['chars_total']:,}")
    print(f"    Chars (no spaces)  : {r['chars_no_space']:,}")
    print(f"    Lines              : {r['lines']:,}")
    print(f"    Paragraphs         : {r['paragraphs']:,}")
    print(f"    Words              : {r['words']:,}")
    print(f"    Unique words       : {r['unique_words']:,}")
    print(f"    Sentences          : {r['sentences']:,}")

    print(f"\n  Averages")
    print(f"    Words per sentence : {r['avg_words_sentence']}")
    print(f"    Avg word length    : {r['avg_word_len']} chars")

    print(f"\n  Top 10 words (stop words excluded)")
    for i, (word, count) in enumerate(r["top_words"], 1):
        bar = "▓" * min(count, 25)
        print(f"    {i:2}. {word:<18} {count:4}  {bar}")

    print(f"\n  Top 8 letters")
    total = max(r["chars_no_space"], 1)
    for letter, count in r["char_freq"]:
        pct = count / total * 100
        bar = "▓" * int(pct * 1.5)
        print(f"    '{letter}'  {pct:5.1f}%  {bar}")

    print(f"\n{sep}\n")


def main():
    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        path = input("Path to text file: ").strip()

    text = read_file(path)
    if text is None:
        return

    r = analyze(text)
    display(r, path)

    if input("Save results to 'analysis.txt'? [y/N]: ").lower() == "y":
        import io, contextlib
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            display(r, path)
        with open("analysis.txt", "w", encoding="utf-8") as f:
            f.write(buf.getvalue())
        print("Saved to analysis.txt")


if __name__ == "__main__":
    main()

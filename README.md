# text_analyzer

Reads a text file and displays detailed statistics: word count, sentence count, paragraph count, top-10 most frequent words, and character frequency.

## Run

```bash
python text_analyzer.py file.txt
# or interactive:
python text_analyzer.py
```

## Output

- Total characters, words, unique words, sentences, paragraphs
- Average word length and words per sentence
- Top 10 words (common stop words excluded)
- Top 8 most frequent letters
- Optional save to `analysis.txt`

Supports UTF-8 and Latin-1 encoded files.

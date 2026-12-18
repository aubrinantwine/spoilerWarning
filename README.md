# Spoiler Warning

A command-line Python program that hides spoilers. Give it a spoiler word and a block of text, and it returns the text with every occurrence of that word replaced by asterisks.

## Example

```
$ python spoiler.py
Input spoiler word: Snape
Input description: Snape kills Dumbledore at the end of the sixth book
***** kills Dumbledore at the end of the sixth book
```

## How It Works

1. **Input**: the program prompts for a spoiler word and a description.
2. **Tokenizing**: it counts the words in the description (splitting on spaces and punctuation), then builds a 2D list with one "bucket" of characters per word.
3. **Matching**: each bucket is converted back into a string with the helper `listToString()` and compared to the spoiler word, ignoring case.
4. **Censoring**: every character in a matching bucket is replaced with `*`, so the censored word keeps its original length.
5. **Output**: the buckets are joined back into a single string.

## Requirements

- Python 3.x
- No third-party packages (uses only the standard library `string` module)

## Project Structure

```
.
├── spoiler.py   # main script
└── README.md
```

## Known Limitations

- Matching is on whole words only. Ex; spoiler `die` will not censor `dies`.
- Apostrophes split words. Contractions like `don't` are treated as two pieces.
- Only a single spoiler word is supported per run.

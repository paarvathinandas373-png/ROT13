# ROT13 Decoder Game

A simple command-line Python game where you decode a word that has been encoded with the ROT13 cipher.

## What is ROT13?

ROT13 is a cipher that shifts each letter 13 places forward in the alphabet. For example, `A` becomes `N` and `Hello` becomes `Uryyb`. Applying ROT13 twice gives back the original text, so the same function can encode and decode.

## How to Play

1. The game picks a random word from a list and shows it in ROT13 form.
2. Type what you think the original word is.
3. If you are correct, you win.
4. If you are wrong, you can choose to try again (`y`) or quit (`n`). The same word stays until you solve it or quit.

## Requirements

- Python 3.x
- No external libraries needed (uses the built-in `random` module)

## How to Run

```
python rot13_game.py
```

(Replace `rot13_game.py` with your file's name.)

## Example

```
the word to be decoded is: Ynagrea
Enter your decoded word: lantern
Congratulations! Your answer is correct
```

## Concepts Used

- Functions
- `for` and `while` loops
- `if` / `elif` / `else`
- `ord()` and `chr()`
- `random.choice()`
- `input()` and `break`

## Possible Improvements

- Attempt counter
- Limited lives
- Hints
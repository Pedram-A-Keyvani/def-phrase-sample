# def-phrase on one page

**Code like a story.** A program reads like a journal of how a job is done: each line says one thing, in
words, and the next says what happens then.
The [guide](GUIDE.md) says more, and [READING.md](https://github.com/Pedram-A-Keyvani/def-phrase-lib/blob/main/READING.md) how it is read.

## A file

```
A hand of cards, and what it is worth.
======================================

The total of the cards in HAND.
Example: the total of [10, 9]
         → 19
-------------------------------
def the total of HAND
    the sum of HAND

"bust", "twenty-one", or the total of HAND.
-------------------------------------------
def what HAND is worth
    "bust" when the total of HAND > 21.
    "twenty-one" when the total of HAND = 21.
    otherwise the total of HAND.

hand is [10, 9, 5]
say what hand is worth

resources
    lib/language
    lib/forms
    lib/console
    lib/lists
    lib/comparison
```

It says `bust`. What the file uses is under `resources`, at its end: `lib/language` is
def-phrase itself, `lib/forms` has `is`, `when`, `for each`, `repeat` and `if ... otherwise`, `lib/console` has `say` and `give`, `lib/lists`
`the sum of`, and `lib/comparison` `>` and `=`.

A comment is plain lines with `---` under them, or `===` under what the file is. Three marks are
enough. There is no comment at the end of a line. The comment over a word
says what it gives, and an `Example:` in it shows it at work (def-phrase's
`make check` runs those of def-phrase-lib). A rule ends with a full stop,
and when it holds the word ends there; with no rules, a word's value is that of its last line. To run several
lines when something holds, ask a question (`total > 21?`) with them indented under it.

| Line | Says |
|---|---|
| `NAME is VALUE` | sets a name: lower case, and it belongs to the body that sets it |
| `VALUE when QUESTION.` | a rule: when it holds, the word gives VALUE and ends there; a step is said the same way, `say "none" when N = 0.` |
| `otherwise VALUE.` | the last of some rules |
| `STEP when QUESTION` | with no full stop, the next line is read all the same |
| `finish with VALUE`, `finish` | ends the word there, as under a question; `finish` gives nothing more |
| `VALUE if QUESTION otherwise OTHER` | one of two values; only the one chosen is worked out |
| `QUESTION ?` (or `is QUESTION ?`) | the lines indented under it run when it holds |
| `if QUESTION`, lines, `otherwise`, lines | the lines under `if` when it holds, else those under `otherwise` |
| `for each ITEM in ITEMS` | the lines indented under it, for each item |
| `repeat COUNT times`, `repeat while QUESTION`, `repeat until QUESTION` | the lines indented under it, again and again |
| `until it QUESTION` | does the line before it again, until what that line names is so; lines indented under it run in between |
| `a THING has PART and PART` | what a thing has: `a size has width and height` gives `a size with width 3 and height 2`, and `the width of SIZE` (resource `lib/things`) |
| `SAID of each ITEM in ITEMS` | a list of what is said of each: `the width of each size in sizes`; `each size in sizes that is large` keeps some |
| `NAME goes up by AMOUNT` | a number changes; `goes down by` too (resource `lib/math`) |
| `√(a² + b²)`, `n!`, `2 × 3`, `7 ÷ 2`, `x ≤ y`, `∑ items` | a formula, as mathematics writes it (resource `lib/formulas`) |
| `say VALUE`, `ask for NAME` (or `give NAME`) | write a line; read one into NAME |
| `it did not work?` | the lines indented under it run when the line before it could not be done; `the reason` says why |
| `give up because MESSAGE` | stop, and say the message, unless a line asks `it did not work?` |

A word's places are in CAPITALS (`the total of HAND`); in its body, `HAND` is what it was given
and `hand` is a name of the body's own. A word cannot set what it was given.

## How a line is grouped

Words say nothing about grouping: a line is read the one way where every word gets what it takes.

| Rule | So |
|---|---|
| a truth goes where a question is asked, or to a step | `say n + 1 > 2` is `say ((n + 1) > 2)` |
| `if ... otherwise` takes whole sides; `both`, `either`, `not` whole questions | `both a > 1 and b < 2` is `both (a > 1) and (b < 2)` |
| signs join whole phrases: `* /` before `+ -`, from the left | `the count of names + 1` is `(the count of names) + 1`; `a + b * c` is `a + (b * c)` |
| a phrase that starts with a word takes all that follows | `say "x: " x` is `say ("x: " x)`; `half of n squared` is `half of (n squared)` |
| one with places at both ends reads from the left | `a minus b plus c` is `(a minus b) plus c` |
| a comma closes all before it, as far as it can | `w / h squared, rounded to 1 place` is `(w / (h squared)), rounded to 1 place` |

A line that still reads two ways is an error showing both. Parentheses group a line any other way.
`def-phrase read FILE` shows how each line was grouped, and an error about a word given the wrong kind of value shows it too:

```
shop.def, line 6: `the count of ITEMS` does not take a whole number
    say the count of 2 + 1
    read as: say ((the count of 2) + 1)
```

## Traps

- **A phrase holds tight.** `twice 3 + 1` is `(twice 3) + 1`, which is 7. Write `twice (3 + 1)`
  for 8.
- **Two names side by side** need text between them: `first "" second` joins them; `first second`
  is not a line.
- **Places in a row** (`def paid AMOUNT BET`) are hard to read: `paid 1 + 1 2` is `paid (1 + 1) 2`.
  Put a word between them: `def paid AMOUNT on BET`.
- **A name and an `is` phrase.** With a name `bust` set, `hand is bust` sets `hand`, and
  `say hand is bust` is an error. Name things apart from the words of phrases.
- **`is between` includes its ends:** `10 is between 1 and 10` holds, as `a random number between 1
  and 6` can give 1 or 6.
- **The full stop counts.** `"A" when n < 10` lets the next line speak too, and the last value said is what the word
  gives; `"A" when n < 10.` is the last word on it. Every rule above an `otherwise` has one. Rules are for words,
  not for the lines a program starts with.
- **`each` reaches as far out as a phrase takes one thing.** Where it could stop in two places the line is refused:
  put brackets around what is said of each, `the count of (each card in HAND that is an ace)`.
- **`HAND` and `hand` are two names.** In a body, the capitals are what the word was given.
- **Two files with a word written alike** stop a line that either reads: choose with
  `(2 + 5 from lib/math)`, `from lib/math:` over lines, or `prefer lib/math` before them.

## Tools

| Command | Does |
|---|---|
| `def-phrase run APP` | build and run |
| `def-phrase read FILE` | each line, grouped |
| `def-phrase words FILE` | every word the file can use, and where it is |
| `def-phrase add APP lib/random` | take one more chapter of the library, or its newest version |
| `def-phrase install APP` | fetch what its `package.txt` lists |

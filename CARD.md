# The card

def-phrase on one page. [The guide](GUIDE.md) teaches it step by step.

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

It says `bust`.

- **A comment** has `---` under it, or `===` under what the file is, and an empty line over it.
- **Places are in CAPITALS**, names in lower case: `HAND` is what the word was given, `hand` is a name.
- **A word gives** the value of its last line, or of the rule that ends it.
- **`resources`** ends the file, and lists the chapters it uses.

## Lines

"Under it" means the lines indented under that line.

| Names and values | |
|---|---|
| `NAME is VALUE` | sets a name |
| `NAME is always VALUE` | sets it once and for all |
| `NAME goes up by AMOUNT`, `goes down by` | changes a number |
| `√(a² + b²)`, `n!`, `2 × 3`, `7 ÷ 2`, `x ≤ y`, `∑ items` | mathematics (`lib/formulas`) |
| `say VALUE`, `ask for NAME` | writes a line, reads one |

| Choices | |
|---|---|
| `QUESTION?` | does what is under it when it holds |
| `if QUESTION` ... `otherwise` | does what is under the one or the other |
| `VALUE if QUESTION otherwise OTHER` | one of two values |

| Rules, in a word | |
|---|---|
| `VALUE when QUESTION.` | when it holds, gives VALUE and ends the word |
| `STEP when QUESTION` | no full stop: the next line is read too |
| `otherwise VALUE.` | the last rule |
| `finish with VALUE`, `finish` | ends the word there |

| Again | |
|---|---|
| `for each ITEM in ITEMS` | does what is under it for each item |
| `repeat COUNT times`, `repeat while QUESTION`, `repeat until QUESTION` | does what is under it again and again |
| `until it QUESTION` | does the line before it again, until that is so; what is under it is done in between |

| Things and lists | |
|---|---|
| `a size has width and height` | a thing and its parts (`lib/things`) |
| `a size with width 3 and height 2` | makes one |
| `the width of SIZE` | a part of it, to read or to set |
| `the width of each size in sizes` | a list: what is said of each |
| `each size in sizes that is large` | those it is true of |

| Trouble | |
|---|---|
| `it did not work?` | does what is under it when the line before could not be done; `the reason` says why |
| `give up because MESSAGE` | stops, and says so |

## Needs and proofs

```
def the share of BILL for PEOPLE
        BILL is at least 0
        PEOPLE is at least 1
    BILL ÷ PEOPLE
    Proofs:
    the result is at least 0

say the share of 50 for 4
```

| Where | Says |
|---|---|
| over the body, further in than it | what the word needs: whoever uses it shows it, with a rule, a question or `until it ...` before the line |
| under `Proofs:`, last | what always holds once the word ends; `the result` is what it gives |

`def-phrase proofs FILE` says what is proven, and `def-phrase build` makes an app only when all is. [More](GUIDE.md#8-prove-a-word).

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

- **A phrase holds tight.** `twice 3 + 1` is `(twice 3) + 1`. Write `twice (3 + 1)`.
- **Two names side by side** need text between them: `first "" second`, not `first second`.
- **Two places in a row** are hard to read. Not `def paid AMOUNT BET` but `def paid AMOUNT on BET`.
- **A name that is also a word of a phrase:** with a name `bust`, `hand is bust` sets `hand`. Pick another name.
- **The full stop counts.** Without it, `"A" when n < 10` lets the next line speak too, and the last value wins.
- **`each` may stop in two places.** Put brackets around what is said of each: `the count of (each card in HAND that is an ace)`.
- **`is between` includes both ends.**
- **Two files with the same phrase** stop the line: [choose one](GUIDE.md#11-when-a-line-is-not-clear).

[READING.md](https://github.com/Pedram-A-Keyvani/def-phrase-lib/blob/main/READING.md) has the rules in full, and the compiler's README [every command](https://github.com/Pedram-A-Keyvani/def-phrase#commands).

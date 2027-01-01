# The card

def-phrase on one page. [The guide](GUIDE.md) teaches it step by step.

## A file

```
A hand of cards, and what it is worth.
======================================

Hand is [10, 9, 5].
Say what hand is worth.

The total of the cards in HAND.
Example: the total of [10, 9]
         → 19
-------------------------------
def the total of HAND
    The sum of HAND.

"bust", "twenty-one", or the total of HAND.
-------------------------------------------
def what HAND is worth
    "bust" when the total of HAND > 21;
    "twenty-one" when the total of HAND = 21;
    otherwise the total of HAND.

resources
    lib/grammar
    lib/forms
    lib/console
    lib/lists
    lib/comparison
```

It says `bust`.

- **It starts at the top:** what happens comes first, and its words under it.
- **A comment** has `---` under it, or `===` under what the file is, and an empty line over it.
- **Places are in CAPITALS**, names in lower case: `HAND` is what the word was given, `hand` is a name.
- **A word gives** the value of its last sentence.
- **A word may be inside another**, indented: a `def`, a `template`. Only that one says it, and it has its places.
- **`resources`** ends the file, and lists the chapters it uses.

## Sentences

| Sign | Says |
|---|---|
| `.` | the sentence ends. The end of its line does not end it: some may share a line, and one may take two |
| `?` or `:` | what comes after belongs to it: one sentence beside it, or those indented under it |
| `;` | or else, between rules |

A sentence may start with a capital: `Say` is `say`, and `Def` is `def`.

## What they say

| Names and values | |
|---|---|
| `NAME is VALUE` | sets a name |
| `NAME is always VALUE` | sets it once and for all |
| `NAME goes up by AMOUNT`, `goes down by` | changes a number |
| `√(a² + b²)`, `n!`, `2 × 3`, `7 ÷ 2`, `x ≤ y`, `∑ items` | mathematics (`lib/formulas`) |
| `say VALUE`, `ask for NAME` | writes a line, reads one |

| Choices | |
|---|---|
| `QUESTION?` | does what belongs to it when it holds |
| `if QUESTION:` ... `otherwise:` | does what belongs to the one or the other |
| `VALUE if QUESTION otherwise OTHER` | one of two values |

| Rules | |
|---|---|
| `VALUE when QUESTION; otherwise VALUE.` | the first that holds is what the word gives, at its end |
| `STEP when QUESTION; otherwise STEP.` | the first that holds is done, anywhere |
| `finish with VALUE`, `finish` | leaves the word there; `Finish with 0 when N < 1.` |

| Again | |
|---|---|
| `for each ITEM in ITEMS:` | does what belongs to it for each item |
| `repeat COUNT times:`, `repeat while QUESTION:`, `repeat until QUESTION:` | does what belongs to it again and again |
| `until it QUESTION` | does the sentence before it again, until that is so; what belongs to it is done in between |

| Things and lists | |
|---|---|
| `a size has width and height` | a thing and its parts (`lib/things`) |
| `NAME is a size with:`, and under it `Width is 3.` | one, its parts under it |
| `a size with width 3 and height 2` | makes one |
| `a size with width and height 2` | the same, where `width` is a name you set: a value with the name of the word before it is said once |
| `the width of SIZE` | a part of it, to read or to set |
| `the width of each size in sizes` | a list: what is said of each |
| `each size in sizes that is large` | those it is true of; `who` for people; more after `and that`, `or that` |
| `each size in sizes whose width > 3` | those a part of which is so |

| Said after it | |
|---|---|
| `SENTENCE, where NAME is VALUE` | what a name in it is: `Say half, where half is total / 2.` |
| `STEP while QUESTION` | does the step again, as long as that is so |
| `whether QUESTION` | the yes or no itself: `Low is whether chips < 10.` |
| `"You have {chips} chips."` | a text with values in it (`lib/joined`); `{{` is the sign itself |

| Trouble | |
|---|---|
| `it did not work?` | does what belongs to it when the sentence before could not be done; `the reason` says why |
| `QUESTION? Give up because MESSAGE.` | stops, and says so: `No PEOPLE? Give up because "nobody came".` |
| `no THINGS` | 0, or an empty list, table or text (`lib/lists`) |

## Needs and proofs

```
Say the share of 50 for 4.

def the share of BILL for PEOPLE
        BILL is at least 0.
        PEOPLE is at least 1.
    BILL ÷ PEOPLE.
    Proofs:
    The result is at least 0.
```

| Where | Says |
|---|---|
| over the body, further in than it | what the word needs: whoever uses it shows it, with a rule, a question or `until it ...` before |
| under `Proofs:`, last | what always holds once the word ends; `the result` is what it gives |

`def-phrase proofs FILE` says what is proven, and `def-phrase build` makes an app only when all is. [More](GUIDE.md#8-prove-a-word).

## How a sentence is grouped

Words say nothing about grouping: a sentence is read the one way where every word gets what it takes.

| Rule | So |
|---|---|
| a truth goes where a question is asked, or to a step | `say n + 1 > 2` is `say ((n + 1) > 2)` |
| `if ... otherwise` takes whole sides; `both`, `either`, `not` whole questions | `both a > 1 and b < 2` is `both (a > 1) and (b < 2)` |
| signs join whole phrases: `* /` before `+ -`, from the left | `the count of names + 1` is `(the count of names) + 1`; `a + b * c` is `a + (b * c)` |
| a phrase that starts with a word takes all that follows | `say "x: " x` is `say ("x: " x)`; `half of n squared` is `half of (n squared)` |
| one with places at both ends reads from the left | `a minus b plus c` is `(a minus b) plus c` |
| it ends at the nearest name when nothing else reads | `the hand of player is bust` is `(the hand of player) is bust` |
| a comma closes all before it, as far as it can | `w / h squared, rounded to 1 place` is `(w / (h squared)), rounded to 1 place` |

A sentence that still reads two ways is an error showing both: name a part after `where`, or close it with a comma. **Brackets are for
formulas**, `2 * (a + b)`; elsewhere they are an error that shows how to say it.
`def-phrase read FILE` shows how each was grouped, and an error about a word given the wrong kind of value shows it too:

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
- **A dot inside quotes is the text's.** The sentence needs its own: `Say "Hello.".`
- **Rules end the word only as its last sentence.** Before that, write `Finish with "A" when n < 10.`
- **What is under `if`, `for each` or `repeat` is done, and gives nothing.** A word that chooses its value says rules, or
  `5 if n > 1 otherwise 6.`
- **`each` may stop in two places.** Name what is said of each: `the count of aces, where aces is each card in HAND that is an ace`.
- **`is between` includes both ends.**
- **Two files with the same phrase** stop the sentence: [choose one](GUIDE.md#11-when-a-sentence-is-not-clear).

[READING.md](https://github.com/Pedram-A-Keyvani/def-phrase-lib/blob/main/READING.md) has the rules in full, and the compiler's README [every command](https://github.com/Pedram-A-Keyvani/def-phrase#commands).

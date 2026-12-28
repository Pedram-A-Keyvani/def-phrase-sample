# The guide

Learn def-phrase in ten short steps. Each example can be run. While you write, keep [the card](CARD.md) open: it has
everything on one page.

1. [Start](#1-start)
2. [Read a program](#2-read-a-program)
3. [Choose](#3-choose)
4. [Do it again](#4-do-it-again)
5. [Write a word](#5-write-a-word)
6. [Things and lists](#6-things-and-lists)
7. [When it does not work](#7-when-it-does-not-work)
8. [Tell a story in chapters](#8-tell-a-story-in-chapters)
9. [Names for the whole file](#9-names-for-the-whole-file)
10. [When a line is not clear](#10-when-a-line-is-not-clear)

Then: [words in C, and flags](#more-words-in-c-and-flags).

## 1. Start

[Install def-phrase](https://github.com/Pedram-A-Keyvani/def-phrase#install), then:

```console
def-phrase new my-app
def-phrase run my-app
```

`my-app/my-app.def` is the program. Write each example below in its place, and run it again.

An example may use a chapter of the library that your app does not have yet. The error gives the line that adds it:

```console
def-phrase add my-app lib/lists
```

## 2. Read a program

```
Greets you, and says how long your name is.
===========================================

ask for name
size is the length of name
say "Hello " name
say "Your name has " size " letters."

resources
    lib/language
    lib/forms
    lib/console
    lib/joined
    lib/text
```

- **Each line does one thing**, from the top down.
- **`name` and `size` are names.** They are in lower case, and `is` sets them.
- **The lines with `===` or `---` under them are a comment.** `===` is for what the file is, `---` for all else. An empty
  line comes before a comment, and nothing is written after a line.
- **`resources` ends the file.** It lists the chapters of words the file uses: `say` is in `lib/console`, `is` in `lib/forms`.
  `lib/language` is always there. When you miss one, the error names it.

The next examples leave the resources out.

To find a phrase, say what you want in your own words:

```console
def-phrase find "the biggest number in a list"
```

## 3. Choose

To run lines only when something is so, ask a question. The lines under it are its answer:

```
score is 72

score ≥ 50?
    say "well done"

if score ≥ 90
    say "excellent"
otherwise
    say "keep going"

say "pass" if score ≥ 50 otherwise "fail"
```

## 4. Do it again

```
for each guest in ["Ada", "Bo"]
    say "Welcome, " guest

repeat 3 times
    say "knock"

ask for answer
until it equals "yes"
    say "Please say yes."
```

`until it ...` does the line before it again, until what that line names is so.

## 5. Write a word

A word is a phrase with a body. What it is given is in CAPITALS:

```
The area of a rectangle.
Example: the area of 3 by 4
         → 12
---------------------------
def the area of WIDTH by HEIGHT
    WIDTH × HEIGHT

"pass" or "fail" for a score.
-----------------------------
def the grade for SCORE
    "pass" when SCORE ≥ 50.
    otherwise "fail".

say the area of 3 by 4
say the grade for 72
```

- **Its value** is that of its last line.
- **`VALUE when QUESTION.`** is a rule. With the full stop, the word ends there when the question holds. `otherwise` is the last rule.
- **Names set in a word** are its own. A word cannot set what it was given.
- **The comment** says what the word gives, with an `Example:`. `def-phrase describe LINE FILE` drafts one.
- **Mathematics** is written as in mathematics (`lib/formulas`): `√(a² + b²)`, `7 ÷ 2`, `n!`, `∑ items`.

## 6. Things and lists

A thing has parts (`lib/things`):

```
a horse has name and odds

bo is a horse with name "Bo" and odds 3
the odds of bo go up by 1
say the name of bo " pays " the odds of bo
```

`each` says one thing of many:

```
a horse has name and odds

horses is [a horse with name "Bo" and odds 3, a horse with name "Max" and odds 9]
say the odds of each horse in horses
say the count of horses
```

To do something for each, use `for each horse in horses`. A list is copied when a name is set to it: changing one does not change
the other.

## 7. When it does not work

The next line tells it (`lib/errors`):

```
The slices each of PEOPLE gets.
-------------------------------
def the share for PEOPLE
    give up because "nobody came" when PEOPLE = 0
    8 ÷ PEOPLE

say the share for 0
it did not work?
    say "No pizza: " the reason
```

- **`it did not work?`** asks about the line before it, with all the lines under that line.
- **`give up because MESSAGE`** is how a word says that it cannot go on.
- With no question, the program stops there and says why. What was done before stays done.

## 8. Tell a story in chapters

Keep the file a program starts in free of `def`: only what happens, in order. Its words go in chapters, a folder for each subject.
Someone who has never seen the language can then read the program, and opens a chapter only to learn how something is done.

```
black-jack/
    package.txt
    black-jack.def            the story
    cards/
        cards.def             the words about cards
    game/
        game.def              the words of the game
```

The story names its chapters under `resources`: `cards`, `game`. A chapter names what it uses the same way, so it can also be used
alone, or in another app. [PACKAGES.md](https://github.com/Pedram-A-Keyvani/def-phrase/blob/main/PACKAGES.md) says how, and what `package.txt` holds.

See [black-jack.def](black-jack/black-jack.def) for a whole story.

## 9. Names for the whole file

A name set in a word is that word's own. Two lines make one for all the words of the file:

```
buy-in is always 100
shared total is 0

def bet AMOUNT
    total is total + AMOUNT

bet buy-in
bet 20
say total
```

- **`is always`** names a value that never changes: a number, a text or a truth.
- **`shared`** names one that does.

Another file takes such a name under its `resources`, with `total from counter`, or `total as visits from counter` to call it `visits`.

## 10. When a line is not clear

The compiler never guesses. A line that can be read two ways is an error that shows both. Say which one you mean:

- **with brackets:** `twice (3 + 1)`
- **with a comma:** `total / 3, rounded to 1 place`
- **with a name** for a part, on a line before

`def-phrase read FILE` shows how each line was read. The card has [the rules](CARD.md#how-a-line-is-grouped) and
[the traps](CARD.md#traps).

When two files both have a phrase that fits, choose the file, for a part, for some lines, or for all that follows:

```
say (2 + 5 from lib/math)

from lib/math:
    say 2 + 5

prefer lib/math
say 2 + 5
```

## More: words in C, and flags

A word can be written in C, for what def-phrase cannot do or for speed. It has a version for each kind of value, and the first that
fits runs:

```
machine A exceeds B
    given int, int, gives bool
        return A > B;
    given value, value, gives bool
        return dl_compare(A, B, where) > 0;
```

| Kind | In C |
|---|---|
| `int`, `bool`, `float` | `int64_t`, `bool`, `double` |
| `text`, `list`, `table` | `dl_text`, `dl_list`, `dl_table` |
| `value` | `dl_value`, of any kind |
| `int or float or text` (after `gives`) | `dl_value`, of one of those kinds |
| `range` (after `gives`) | `dl_range(first, last)` |
| `nothing` | `given nothing`: the word takes nothing |

- The body borrows what it is given, and the caller owns what it returns: return something it was given with `dl_keep`.
- `where` is the line that used the word, for `dl_error(where, ...)`.
- The lines under `shared c` are C that words share.

### The parts of a def

A def may say more of itself, on lines under three titles, in this order:

- **`Phrase:`** how its phrase is said, a line for each flag below. `Body:` goes over its steps then.
- **`Body:`** its steps. With nothing under `Phrase:`, they need no title.
- **`Proofs:`** what always holds, a question on each line: of its places, or of what it gives.

A flag is a short sentence about the word or one of its places. A word in C has them in brackets: `machine[NAME is set] ask for NAME`.

**`HTML is a word`** — a word in capitals is a place, unless you say that it is a word of the phrase:

```
def VALUE as HTML
    Phrase:
    HTML is a word
    Body:
    "<p>" VALUE "</p>"

say "hello" as HTML
```

**`NAME is set`** — the word sets the name it is given, to what the word gives:

```
def keep twice VALUE as NAME
    Phrase:
    NAME is set
    Body:
    2 × VALUE

keep twice 5 as size
say size
```

**`ITEM is changed`** — the word changes a name that has a value:

```
def double ITEM
    Phrase:
    ITEM is changed
    Body:
    ITEM is 2 × ITEM

size is 5
double size
say size
```

**`ITEM is taken as written`** — the place takes the word that is written there, as a text, and not the value of that name:

```
def TEXT painted COLOR
    Phrase:
    COLOR is taken as written
    Body:
    TEXT " in " COLOR

say "a door" painted green
```

It says `a door in green`, though no `green` was set.

**`REST is 0 when left out`** — a line may leave the place out, and this is its value then.

**`REST is less than 100`**, under `Proofs:` — a limit, which tells the compiler how to read a line:

```
def AMOUNT pounds REST
    Phrase:
    REST is 0 when left out
    Body:
    AMOUNT × 100 + REST
    Proofs:
    REST is less than 100

def AMOUNT pence
    AMOUNT
    Proofs:
    AMOUNT is less than 100

say 2 pounds
say 2 pounds 3 pence
```

It says `200`, then `203`. Without the limits, `2 pounds 3 pence` could also be `(2 pounds 3) pence`, and the compiler would ask which.
But that is 203 pence, over the limit, so only `2 pounds (3 pence)` is left. The compiler still asks about `2 pounds x pence`, as it
cannot know `x` yet: write `2 pounds (x pence)`. A limit may be said in any words, `REST is at most 99` too.

**Any question of the places** may stand under `Proofs:`. Each line holds at every use of the def:

```
def share AMOUNT among PEOPLE
    Body:
    AMOUNT / PEOPLE
    Proofs:
    PEOPLE is at least 1
    PEOPLE is at most AMOUNT

for each people in numbers from 1 to 3
    say share 12 among people

guests is the length of ""
say share 12 among guests
it did not work?
    say the reason
```

It says `12`, `6`, `4`, then ``PEOPLE of `share AMOUNT among PEOPLE` is at least 1, and here it is 0``. Without `it did not work?`,
the program stops there, and the error shows the line that used the def.

The compiler proves what it can and leaves that check out: a number in the line, the numbers a loop goes through, a remainder,
what a question or a rule above the line said (`guests < 100?`), and what the def around the line promises itself.
A line it cannot prove is asked as the program runs, one question at each use.

**`the result`**, under `Proofs:`, is what the def gives:

```
def the discount on PRICE
    Body:
    0 when PRICE is less than 100.
    PRICE - 90
    Proofs:
    PRICE is at least 0
    the result is at least 0

say the discount on 120
```

It says `30`. Such a line is about the def itself, so it is asked once, as the def ends, and an error shows that line of the def with the
values it was given. Here the compiler proves it: `0` is at least 0, and below the first line PRICE is 100 or more. A line that uses
the def relies on it, so more is proved there.

`def-phrase proofs FILE` lists each line under `Proofs:`, and whether it is *proved* or *checked while running*. The editor shows
the same at the end of the line.

**`for each NAME in [...]`** — makes one word for each:

```
def AMOUNT UNIT in meters
    Phrase:
    for each UNIT SIZE in [km 1000, cm 0.01]
    Body:
    AMOUNT × SIZE

say 5 km in meters
say 20 cm in meters
```

**`only in this chapter`** — a step of the chapter's other words, which no one else can say or find.

The rest, mostly for words in C, are in [flags.def](https://github.com/Pedram-A-Keyvani/def-phrase-lib/blob/main/language/flags.def), each with a comment. For more, go on to
[READING.md](https://github.com/Pedram-A-Keyvani/def-phrase-lib/blob/main/READING.md), the exact rules, or [KERNEL.md](https://github.com/Pedram-A-Keyvani/def-phrase/blob/main/KERNEL.md), to add to the language itself.

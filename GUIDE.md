# Writing an app with def-phrase-lib

**Code like a story.** Tell what happens, one thing a line, in plain words; the next line tells what
happens then. [Here](#a-program-that-reads-like-a-journal) is how, and the [manifesto](https://github.com/Pedram-A-Keyvani/def-phrase/blob/main/MANIFESTO.md) says why.

An app is a folder with a `package.txt`. It says which file the program starts in and what it takes from outside,
and the words come from there, mostly from [def-phrase-lib](https://github.com/Pedram-A-Keyvani/def-phrase-lib).
This is how an app is written. [READING.md](https://github.com/Pedram-A-Keyvani/def-phrase-lib/blob/main/READING.md) in def-phrase-lib says how its lines are read,
and [README.md](README.md) here says how to run the samples, all of which are written this way.

```console
def-phrase new my-app       # my-app/package.txt, my-app.def and a package.sum
def-phrase run my-app
```

`my-app/package.txt`:

```
start my-app.def

lib from github.com/Pedram-A-Keyvani/def-phrase-lib
    language  v0.1.0
    console   v0.1.0
```

`lib` is what the app calls the library, and each line under it is a chapter the app takes, with its version.
`def-phrase add my-app lib/random` writes the line for one more.

## A program

A program is a file of lines. It ends with `resources`: under that line are the names of the
chapters it uses, each a folder of words: the app's own, or those its `package.txt` lists.

```
The Fibonacci number of a size you give.
========================================

The NUMBER-th Fibonacci number: each is the sum of the two before it.
Example: fibonacci 10
         → 55
---------------------------------------------------------------------
def fibonacci NUMBER
    lower is NUMBER - 1
    lowest is NUMBER - 2
    NUMBER if NUMBER < 2 otherwise fibonacci lower + fibonacci lowest

ask for size
say fibonacci size

resources
    lib/language
    lib/forms
    lib/console
    lib/comparison
    lib/math
```

`lib/language` is def-phrase itself: it reads these lines, and has `def`. `lib/forms` has `is`
and `if ... otherwise`, `lib/console` `ask for` and `say`, `lib/comparison` `<`, and `lib/math`
`+` and `-`.

- **A comment** is plain lines with `---` under them, or `===` under what the file is, at its top.
  Three marks are enough. Its lines are the ones just over the marks, back to an empty line, so a
  comment in a body has an empty line over it. There is no
  comment at the end of a line. The comment over a word says what it gives, with an `Example:`.
  `def-phrase describe LINE FILE` drafts one from the def at LINE, a line for each of its lines.
- **A word** is a phrase with a body. Words in capitals, like `NUMBER`, stand for what it is given.
- **A body's value** is that of its last line that has one.
- **A name** exists in the body that sets it. A word cannot set what it was given.
- **Lists and tables** are copied when a name or another list or table keeps them.
- **A question** is a line ending in `?`; the lines indented under it run if it is true.
- **A rule** is a fact and when it is so: `VALUE when QUESTION.` The full stop is the end of the matter: when the
  question holds, the word gives VALUE and ends there. `otherwise VALUE.` is the last of them. With no full stop, the
  next line is read as well, and the value said last is the one given. A rule may be a step too:
  `say "nobody came" when PEOPLE = 0.` To run several lines only when something holds, ask a question, or use
  `if` and `otherwise`:

  ```
  def grade SCORE
      "pass" when SCORE >= 50.
      otherwise "fail".

  score >= 50?
      say "well done"

  if score >= 50
      say "well done"
  otherwise
      say "try again"
  ```

  `grade` gives "pass" and ends when the score is 50 or more. The lines under the question run if
  it is true; those under `if` run if it is true, else those under `otherwise`.
- **A loop** runs the lines indented under it: `for each ITEM in ITEMS`, `repeat COUNT times`,
  `repeat while QUESTION`, `repeat until QUESTION`.
- **`until it ...`** does the line before it again, until what that line names is so. The lines under it run in
  between, so nothing is said twice:

  ```
  ask for number
  until it equals 0
      add number to numbers
  ```
- **A thing and its parts** (resource `lib/things`) are introduced in one line, and then spoken of:

  ```
  a horse has name and odds

  bo is a horse with name "Bo" and odds 3
  the odds of bo goes up by 1
  say the name of bo " pays " the odds of bo
  ```
- **`each`** says one thing of many: `the odds of each horse in horses` is a list, and
  `each horse in horses that has "name"` keeps those it is true of. To do something for each, write
  `for each horse in horses`, with the lines under it.

## A program that reads like a journal

Keep the file a program starts in, its story, free of `def`: only what it does, in order, and its
`resources`. The words it is told in go in chapters. Someone who has never seen
the language can then read the program as they would a README, and opens a chapter only to learn
how it is done. `black-jack.def` is told this way, in the words of the chapters `game` and `cards`.

## Chapters

```
black-jack/
    package.txt
    black-jack.def            the story
    cards/
        cards.def             the words about cards
    game/
        game.def              the words of the game
```

A chapter is a folder, about one thing, with all it needs: its files name what they use under `resources`, and nothing
is counted on that is not there. So it can be read, checked (`def-phrase check black-jack/cards/cards.def`) and used
alone, and chapters can be read in any order. The story names the ones it tells with (`cards`, `game`), and a chapter
names another the same way.

The one `package.txt` is for the whole app, and chapters depend on it, not it on them: they are not listed there. A chapter another
app can use as well is taken from its repository (`def-phrase add my-app github.com/someone/black-jack/cards`), or, when both apps
are in one, by its folder: `bmi from ../bmi` in `website/package.txt` lets the website name the chapter `bmi/body-mass`.
def-phrase's [README](https://github.com/Pedram-A-Keyvani/def-phrase#packages) says how one gets a version.

A phrase that starts with a word of its own reads best there: in `say "You: " the cards of hand`
there is one way to group the line, where `say "You: " hand shown` has two and needs brackets.

Trouble is a part of the story too. It is not planned for inside a line; the next line tells it, as in
`bmi.def`:

```
tell the bmi of weight and height
it did not work?
    say "I cannot tell your BMI: " the reason
```

- **`it did not work?`** (resource `lib/errors`) asks about the line before it, with all the lines under that
  line: after a loop, the loop. The lines under the question run when it could not be done, and
  `the reason` says why.
- **`give up because MESSAGE`** is how a word says that it cannot go on:
  `give up because "nobody came" when PEOPLE = 0`.
- When no line asks, the program stops there and says why. What was done before the trouble stays
  done, and a name the line was to set may not be set: set it under the question.
- A name that was never set is a mistake in the program, and no question hides it.

## Keywords

The words that a library gives a program to write words with. They come from `def-phrase-lib`; the compiler reads
only [a few of its own](https://github.com/Pedram-A-Keyvani/def-phrase/blob/main/KERNEL.md#the-six-words).

| Keyword | Where |
|---|---|
| `def`, `machine` | [Writing a word](#writing-a-word) |
| `given`, `gives` | [Writing a word](#writing-a-word) |
| `cshared` | [Writing a word](#writing-a-word) |
| `[inside NAMES]` | [Which word reads a line](#which-word-reads-a-line) |
| `shared`, `NAME from FILE` | [Shared names](#shared-names) |
| `is always` | [Names that never change](#names-that-never-change) |
| `prefer`, `from NAME:`, `(... from NAME)` | [Which word reads a line](#which-word-reads-a-line) |
| `[for NAME in ...]`, `[literal NAME]` | [Arguments and flags](#arguments-and-flags) |
| `[NAME has its name]`, `[ITEM is its name]` | [Arguments and flags](#arguments-and-flags) |
| `answers` | [READING.md](https://github.com/Pedram-A-Keyvani/def-phrase-lib/blob/main/READING.md#questions-answered-while-compiling) |
| `is`, `if ... otherwise`, `for each`, `repeat` | [A program](#a-program), and `forms` in [the library](#the-library) |

## Writing a word

In def-phrase:

```
def NUMBER squared
    NUMBER * NUMBER
```

Or in C, one version for each kind of value it takes. The first that fits runs.

```
machine A > B
    given int, int, gives bool
        return A > B;
    given value, value, gives bool
        return dl_compare(A, B, where) > 0;
```

| After `given` and `gives` | In C |
|---|---|
| `int`, `bool`, `float` | `int64_t`, `bool`, `double` |
| `text`, `list`, `table` | `dl_text`, `dl_list`, `dl_table` |
| `value` | `dl_value`, of any kind |
| `range` (after `gives`) | `dl_range(first, last)` |
| `int or float or text` (after `gives`) | `dl_value`, of one of those kinds |
| `nothing` | `given nothing`: the word takes nothing |

A C body borrows what it is given, and what it returns is the caller's: use
`dl_keep` to return something it was given. `where` says which line used the word,
for `dl_error(where, ...)`. The lines under `cshared` hold C that words share.

## Shared names

A name belongs to the body that sets it. For data that words share while the app runs, declare it
once with `shared`:

```
shared total is 0

def count ONE
    total is total + ONE

resources
    lib/language
```

`total` is the same variable in all of this file's words and lines. Another file gets it only by
asking under its `resources`, and the file's name alone there does not:

```
resources
    total from counter
    total as visits from counter
```

The first makes `total` here counter's; the second gives it a name of your own. That takes the one name, not the file's words, and is not passed on. Without it, a `total` set in a
word is that word's own. What was given to a word hides a shared name. Data fixed when the program is written is better kept in the
kernel, which is looked up while compiling.

## Names that never change

`NAME is always VALUE` names a number, a text or a truth once and for all:

```
buy-in is always 100
chips is buy-in
```

A line that sets `buy-in` again, anywhere, is an error, so a value the program counts on is written
once and stays what it says. The file's words read it, and another file takes it as it takes a shared
name, with `buy-in from FILE` under `resources`. A list or a table is not one, as what is in it can change.

## Which word reads a line

A word says nothing about how it groups. The compiler reads a line every way its words could
group it, and keeps the one way where each word gets what it takes, in the shape its words have:

1. A truth goes where a question is asked (`both`, `if`, `when`) or to a step like `say`, unless it
   is one word or in brackets. `+ - * /` take numbers.
2. `if ... otherwise` takes whole sides, and `both`, `either` and `not` whole questions.
3. Signs and comparisons join whole phrases, `* /` before `+ -`, from the left: `2 + 3 * 4` is
   `2 + (3 * 4)`, and `the length of name + 1 > 2` is `((the length of name) + 1) > 2`. A phrase
   `A is ... B` compares whole phrases too: `weight / height is more than 25` is
   `(weight / height) is more than 25`.
4. A phrase that starts with a word takes all that follows it (`half of n squared` is
   `half of (n squared)`); one with places at both ends reads from the left (`a minus b plus c` is
   `(a minus b) plus c`).
5. A comma closes all that came before it, as far as it can: `weight / height squared, rounded
   to 1 place` rounds the whole division. Parentheses group a line any other way.
6. Where the kinds cannot tell, a word says what it goes inside: number-words has
   `COUNT hundred [inside thousand million billion]`.

A line that still reads two ways is an error that shows both readings; say which with brackets,
a comma, or a name for a part. If words from two files read a line equally well, that is an error
that shows what each does and how to choose. The language has three ways, from the nearest:

```
say (2 + 5 from lib/math)
from lib/vectors:
    say a + b
prefer lib/math, lib/vectors
say c + d

resources
    lib/language
```

The words in the brackets take lib/math's, the lines under `from lib/vectors:` take lib/vectors',
and the lines after `prefer` at its indent take lib/math's, else lib/vectors'.

`from lib/vectors` without the colon says the same. A file names itself to take its own word: `(2 + 5 from hello-world)`. `def-phrase read FILE` shows how each line was grouped, and an error about a word given
the wrong kind of value shows the grouping of its line. The [card](CARD.md) has all of it on one
page, with the traps.

Phrases written one under another, with no body between, share the next body.

## Arguments and flags

Arguments are words in capitals (`PERCENT percent of WHOLE`). Flags go in brackets after the
language: `machine[for SIGN in [>=, >, <=, <]] A SIGN B` makes the four orders from one body.

An abbreviation is in capitals too, so say that it is part of the phrase:
`def[literal HTML] VALUE as HTML`. An argument that the body never uses is reported as an error.

`[NAME has its name]` makes NAME the name of a variable: the word gets the name as
a text, and the variable gets what the word gives. `give NAME` and `NAME is VALUE` are written that
way, and the place need not be the first: `def[NAME has its name] keep VALUE as NAME`.

`[ITEM is its name]` makes the value of ITEM the name written there, as a text: with
`def[ITEM is its name] ITEM of TABLE` and the body `TABLE[ITEM]`, `x of point` is what `point` has at "x", and
`x of point is 3` sets it.

## The library

[def-phrase-lib](https://github.com/Pedram-A-Keyvani/def-phrase-lib) is the book of the language's own
words, a chapter for each subject: its README lists them. The rule: **a word is written in def-phrase unless it cannot be**.
C is for what def-phrase is built on (arithmetic, text and list access, the clock, chance)
and for the few words whose speed matters (`the sum of`, `the largest of`, comparisons). Words
that only combine other words, like `the average of`, `the first item of`, `a random item of`,
`is between` and `is empty`, are def-phrase. One meaning has one phrase.

An error inside a library word is reported at the line of the program that used it.

The samples in this repository show these words at work: `hello-world` and `bmi` are the smallest,
`black-jack` and `times-table` use lists and loops, `benchmarks` are small programs read from the input,
and `website` defines its own words (`html`, `css` and `javascript` blocks, a web server) inside the app.

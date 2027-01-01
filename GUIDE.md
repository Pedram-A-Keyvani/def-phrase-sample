# The guide

Learn def-phrase in eleven short steps. Each example can be run. While you write, keep [the card](CARD.md) open: it has
everything on one page.

1. [Start](#1-start)
2. [Read a program](#2-read-a-program)
3. [Choose](#3-choose)
4. [Do it again](#4-do-it-again)
5. [Write a word](#5-write-a-word)
6. [Things and lists](#6-things-and-lists)
7. [When it does not work](#7-when-it-does-not-work)
8. [Prove a word](#8-prove-a-word)
9. [Tell a story in chapters](#9-tell-a-story-in-chapters)
10. [Names for the whole file](#10-names-for-the-whole-file)
11. [When a sentence is not clear](#11-when-a-sentence-is-not-clear)

Then: [words in C, and flags](#more-words-in-c-and-flags).

## 1. Start

[Install def-phrase](https://github.com/Pedram-A-Keyvani/def-phrase#install), then:

```console
def-phrase new my-app from github.com/Pedram-A-Keyvani/def-phrase-lib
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

Ask for name. Say "Hello " name.

Size is the length of name.
Say "Your name has {size} letters.".

resources
    lib/grammar
    lib/forms
    lib/console
    lib/joined
    lib/text
```

- **Each sentence does one thing**, and ends with a dot. The end of its line does not end it, so sentences that belong together can
  make a paragraph.
- **`name` and `size` are names.** They are in lower case, and `is` sets them. Any sentence may start with a capital.
- **The lines with `===` or `---` under them are a comment.** `===` is for what the file is, `---` for all else. An empty
  line comes before a comment, and none is written beside a sentence.
- **`resources` ends the file.** It lists the chapters of words the file uses: `say` is in `lib/console`, `is` in `lib/forms`.
  `lib/grammar` is always there. When you miss one, the error names it.

The next examples leave the resources out.

To find a phrase, say what you want in your own words:

```console
def-phrase find "the biggest number in a list"
```

## 3. Choose

To do something only when a question holds, ask it. What comes after the `?` belongs to it: one sentence beside it, or as many as you
like, indented under it. A `:` does the same:

```
Score is 72.

Score ≥ 50? Say "well done".

If score ≥ 90:
    Say "excellent".
    Say "You may skip the next test.".
Otherwise: say "keep going".

Say "pass" if score ≥ 50 otherwise "fail".
```

## 4. Do it again

```
For each guest in ["Ada", "Bo"]: say "Welcome, " guest.

Repeat 3 times: say "knock".

Ask for answer. Until it equals "yes": say "Please say yes.".
```

`until it ...` does the sentence before it again, until what that one names is so.

## 5. Write a word

A word is a phrase with a body. What it is given is in CAPITALS:

```
Say the area of 3 by 4.
Say the grade for 72.

The area of a rectangle.
Example: the area of 3 by 4
         → 12
---------------------------
def the area of WIDTH by HEIGHT
    WIDTH × HEIGHT.

"pass" or "fail" for a score.
-----------------------------
def the grade for SCORE
    "pass" when SCORE ≥ 50;
    otherwise "fail".
```

- **Its value** is that of its last sentence.
- **`VALUE when QUESTION; otherwise VALUE.`** are rules, with "or else" for each `;`. The first that holds is the one.
- **A rule can do something too:** `Say "low" when chips < 10; otherwise say "fine".`
- **`Finish with VALUE when QUESTION.`** leaves the word early. Nothing else does.
- **Names set in a word** are its own. A word cannot set what it was given.
- **The comment** says what the word gives, with an `Example:`. `def-phrase describe LINE FILE` drafts one.
- **Mathematics** is written as in mathematics (`lib/formulas`): `√(a² + b²)`, `7 ÷ 2`, `n!`, `∑ items`.

## 6. Things and lists

A thing has parts (`lib/things`):

```
A horse has name and odds.

Bo is a horse with name "Bo" and odds 3.
The odds of bo go up by 1.
Say the name of bo " pays " the odds of bo.
```

One with more to say has its parts under it. One that is left out is not there, and a part may be a thing with its own parts under it:

```
A horse has name, odds and owner.
An owner has name.

Bo is a horse with:
    Name is "Bo".
    Odds is 3.
    Owner is an owner with:
        Name is "Ann".
Say the name of the owner of bo.
```

A value with the name of its part is said once. When `odds` is a name you set, write `a horse with name "Bo" and odds`, not `odds odds`.
It is so in every phrase where a place has the name of the word before it.

`each` says one thing of many:

```
A horse has name and odds.

Horses is [a horse with name "Bo" and odds 3, a horse with name "Max" and odds 9].
Say the odds of each horse in horses.
Say the count of horses.
```

To take only some, say which after `that`, `who` or `whose`:

```
Say each n in numbers from 1 to 9 that is more than 6 and that is less than 9.
Say the odds of each horse in horses whose odds is more than 5.
```

To do something for each, use `for each horse in horses`, with `that` and the others too. A list is copied when a name is set to it: changing one does not change
the other.

## 7. When it does not work

The next sentence tells it (`lib/errors`):

```
Say the share for 0. It did not work? Say "No pizza: " the reason.

The whole slices each of PEOPLE gets.
-------------------------------------
def the share for PEOPLE
    No PEOPLE? Give up because "nobody came".
    ⌊8 ÷ PEOPLE⌋.
```

- **`it did not work?`** asks about the sentence before it, with all that is under that one.
- **`give up because MESSAGE`** is how a word says that it cannot go on. What makes it give up is asked first, as it happens: `No PEOPLE? Give up because ...`.
- **`no THINGS`** holds for 0, and for an empty list, table or text (`lib/lists`): `No cards?`
- With no question, the program stops there and says why. What was done before stays done.

## 8. Prove a word

An example shows that a word is right once. A proof shows it for every value, before the program runs:

```
Ask for people. Until it is at least 1: say "Somebody has to pay.".
Say the share of 50 for people.

What each of PEOPLE pays of BILL.
Example: the share of 50 for 4
         → 12.5
---------------------------------
def the share of BILL for PEOPLE
        BILL is at least 0.
        PEOPLE is at least 1.
    BILL ÷ PEOPLE.
    Proofs:
    The result is at least 0.
```

- **A need** goes over the body, further in than it: `PEOPLE is at least 1`. Whoever uses the word shows it first, here with
  `until it is at least 1`. A rule or a question before it shows one too.
- **`Proofs:`** goes last: what always holds once the word ends, a question each. `the result` is what the word gives.
- **`def-phrase proofs FILE`** says `is proven` of each, or why not. Without the `until` sentence above, it says:

```text
the program's lines
    line 13: `the share of 50 for people` needs `people is at least 1`, and nothing before it shows that
```

Proofs make a chain: a word rests on what the words in it prove. The tip here rests on `the share`:

```
Say the tip of each of 4 on 80.

def the share of BILL for PEOPLE
        BILL is at least 0.
        PEOPLE is at least 1.
    BILL ÷ PEOPLE.
    Proofs:
    The result is at least 0.

def the tip of each of PEOPLE on BILL
        BILL is at least 0.
    0 when PEOPLE < 1;
    otherwise the share of (BILL ÷ 10) for PEOPLE.
    Proofs:
    The result is at least 0.
```

- **Any phrase** may stand under `Proofs:`, once it has proven something of itself.
- **`def-phrase run`** runs a program that is not all proven. It says how many are left, and asks each need as it goes: one that
  does not hold is an error, which `it did not work?` can tell.
- **`def-phrase build`** makes an app only when all is proven.
- That a loop ends is not proven.

## 9. Tell a story in chapters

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

**When is it finished?** When the story has no `def`, each file and each word has a comment, and each word says what it needs and
[what it proves](#8-prove-a-word). `def-phrase check` and `def-phrase proofs` say what is missing.

## 10. Names for the whole file

A name set in a word is that word's own. Two sentences make one for all the words of the file:

```
Buy-in is always 100.
Shared total is 0.

Bet buy-in. Bet 20.
Say total.

def bet AMOUNT
    Total is total + AMOUNT.
```

- **`is always`** names a value that never changes: a number, a text or a truth.
- **`shared`** names one that does.

Another file takes such a name under its `resources`, with `total from counter`, or `total as visits from counter` to call it `visits`.

## 11. When a sentence is not clear

The compiler never guesses. A sentence that can be read two ways is an error that shows both. Say which one you mean:

- **with a name** for a part: `Say 2 pounds rest, where rest is x pence.`
- **with a comma:** `total / 3, rounded to 1 place`
- **with brackets,** in a formula: `twice (3 + 1)`

`def-phrase read FILE` shows how each sentence was read. The card has [the rules](CARD.md#how-a-sentence-is-grouped) and
[the traps](CARD.md#traps).

When two files both have a phrase that fits, choose the file, for a part, for some sentences, or for all that follows:

```
Say (2 + 5 from lib/math).

From lib/math: say 2 + 5.

Prefer lib/math.
Say 2 + 5.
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

Under its line, a def has:

1. what is said of it, further in than the body, if anything: a **flag**, or a [**need**](#8-prove-a-word), which whoever uses the def shows first
2. its sentences
3. [`Proofs:`](#8-prove-a-word) and what always holds once it ends, if anything

A flag is a short sentence about the def or one of its places. These are the ones you use most. A word in C has them the same way.

**`HTML is a word`** — a word in capitals is a place, unless you say that it is a word of the phrase:

```
Say "hello" as HTML.

def VALUE as HTML
        HTML is a word.
    "<p>" VALUE "</p>".
```

**`NAME is set`** — the word sets the name it is given, to what the word gives:

```
Keep twice 5 as size.
Say size.

def keep twice VALUE as NAME
        NAME is set.
    2 × VALUE.
```

**`ITEM is changed`** — the word changes a name that has a value:

```
Size is 5.
Double size.
Say size.

def double ITEM
        ITEM is changed.
    ITEM is 2 × ITEM.
```

**`ITEM is taken as written`** — the place takes the word that is written there, as a text, and not the value of that name:

```
Say "a door" painted green.

def TEXT painted COLOR
        COLOR is taken as written.
    TEXT " in " COLOR.
```

It says `a door in green`, though no `green` was set.

**`REST is 0 when left out`** — a sentence may leave the place out, and this is its value then.

**`REST is less than 100`** — a need. For a number it is a limit too, which tells the compiler how to read a sentence:

```
Say 2 pounds.
Say 2 pounds 3 pence.

def AMOUNT pounds REST
        REST is 0 when left out.
        REST is less than 100.
    AMOUNT × 100 + REST.

def AMOUNT pence
        AMOUNT is less than 100.
    AMOUNT.
```

It says `200`, then `203`. Without the limits, `2 pounds 3 pence` could also be `(2 pounds 3) pence`, and the compiler would ask which.
But that is 203 pence, over the limit, so only `2 pounds (3 pence)` is left. The compiler still asks about `2 pounds x pence`, as it
cannot know `x` yet: write `2 pounds rest, where rest is x pence`. A limit may be said in any words, `REST is at most 99` too.

**`for each NAME in [...]`** — makes one word for each:

```
Say 5 km in meters.
Say 20 cm in meters.

def AMOUNT UNIT in meters
        For each UNIT SIZE in [km 1000, cm 0.01].
    AMOUNT × SIZE.
```

**`only in this chapter`** — a step of the chapter's other words, which no one else can say or find.

The rest, mostly for words in C, are in [flags.def](https://github.com/Pedram-A-Keyvani/def-phrase-lib/blob/main/grammar/flags/flags.def), each with a comment. For more, go on to
[READING.md](https://github.com/Pedram-A-Keyvani/def-phrase-lib/blob/main/READING.md), the exact rules, or [KERNEL.md](https://github.com/Pedram-A-Keyvani/def-phrase/blob/main/KERNEL.md), to add to the language itself.

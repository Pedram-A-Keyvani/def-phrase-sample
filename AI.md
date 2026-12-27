# Writing def-phrase as an AI

def-phrase is not in any training data, and its words are phrases of ordinary English, so a phrase that
sounds right is often not a word. Do not write from memory: look the words up, and let the compiler
tell you what is wrong. The [card](CARD.md) is the language on one page; this page is how to work.

## Before writing

1. Start from a plan: say what the program does in plain words, and `def-phrase plan` writes it.
   `def-phrase plan "ask for the height and the weight. the bmi is the weight divided by the height
   squared. say the bmi rounded to 1 place"`. It drafts the program a step at a
   time: `it` and `them` are the last value named, and a line indented under another is a part of it.
   The lines say what they do, so a step gets no comment. For a step that works out a value no phrase
   says, it writes a new word over the program (`def[literal BMI] BMI of HEIGHT and WEIGHT`), its body
   what is left to describe (`describe how you want to calculate BMI`, with `---` under it), and its line
   in the step's place (`bmi is BMI of height and weight`); other steps no phrase says stay comments,
   with the closest phrases. A value it works out that no step after uses is said (`say "The BMI is: "
   bmi`). Describe the new word in its body, in words, and plan that: a plan under a def's line is its body:
   `def-phrase plan "def the bmi of HEIGHT and WEIGHT
       the weight divided by the height squared"` writes `WEIGHT / HEIGHT squared`. Comments are for what a word does, over its
   header. Check the draft with `def-phrase problems` before you build on it; `def-phrase plan --json
   "..."` gives each step, its lines and the phrases closest to it. `def-phrase help` lists the other
   commands, and a line the compiler cannot read says when a plan could write it.
2. Read the language and its phrases once: `def-phrase index --models > PHRASES.md`. It gives the
   kernel's page (KERNEL.md), says how a program and a new word are written and how a line is grouped, then lists every phrase of every
   library, a line each, under the resource that brings it, with what it does, an example and the
   kinds it takes (`def-phrase index` alone gives the phrases).
3. For one thing: `def-phrase find "add 3 to the list and then say the sum of it"`. Under `write:` it gives
   the lines as the phrases say them (`add 3 to list`, `say the sum of list`), each with the resource it
   needs; then it ranks the phrases that say something like it, with what each does, an example and the
   kinds it takes. It matches a phrase's words, the comment that says what it does, and a few words
   that mean the same (`biggest` finds `the largest of`, `how many` finds `the count of`): read what it writes
   before you take it. `def-phrase find --json "..."` gives the same as JSON, and
   `def-phrase problems --json PROGRAM` gives the error with its line, column and the resource it needs.
4. Copy the shape of a sample ([black-jack](black-jack/black-jack.def) is the fullest) and change it: the
   program holds no `def`, only what it does in order, and its words are in chapters, a folder for each subject (`cards/cards.def`).

## While writing

- **A file ends with its `resources`.** Under that line, indented, is the name of each library it
  uses, one a line. The compiler has no words of its own: `def` is in
  `lib/language`, `say` in `lib/console`, `is` and `for each` in `lib/forms`, `sum of` in `lib/lists`.
  A file reads only with its own resources, not with those of the files it uses. So every
  program has `lib/language` there: def-phrase reads its lines. When the compiler says a chapter is not listed in
  `package.txt`, run the `def-phrase add` line it gives.
- **Write the phrase as it is listed.** `the sum of NUMBERS` is `the sum of nums`, not `sum nums` or
  `summ of nums`. A word that is nearly right is not a word.
- **Put a comment over every word you define.** A comment is plain lines with `---` under them,
  or `===` under what the file is, at its top; three marks are enough. It says what the word gives,
  with an `Example:` and the result on the next line, under it; `make check` runs the examples of
  the library. `def-phrase describe LINE FILE` drafts it from the def at LINE: a line for each of
  its lines, a sign said in words (`N * 2` is `N times 2`); for a word that gives one of a few
  values, them and an example (`"underweight", "healthy" or "overweight" for a BMI.`). Say why the
  word is there yourself. There is no `//`, and no comment at the end of a line:

  ```
  The total of the cards in HAND.
  Example: the total of [10, 9]
           → 19
  ---
  def the total of HAND
      the sum of HAND
  ```
- **Parenthesize what you are not sure of.** A phrase that starts with a word takes all that follows
  (`say "x: " x` is `say ("x: " x)`), so a line often reads other than it looks.
- **A list or a table is copied when a name is set to it**, as in `other is basket`: changing one does not change the other.
- **A rule ends with a full stop.** `"bust" when the total of HAND > 21.` is a line of its own in a word, and when it holds the word ends and gives "bust"; the last rule is `otherwise the total of HAND.` Without the full stop the next line is read too.
  To run several lines only when something holds, write a question, `total > 21?`, with the lines indented under it, or `if` with `otherwise`.
- **A loop's lines are indented under it**: `for each card in hand`, `repeat 3 times`, `repeat while total < 17`.
- **Doing a line again is said with `it`**: `ask for number`, then `until it equals 0` under it, with the lines that run in between indented under that. Never write the asking line twice.
- **A thing has parts**: `a horse has name and odds` (resource `lib/things`), then `a horse with name "Bo" and odds 3` and `the odds of bo`. Do not build a table by hand for it.
- **One thing said of many is `each`**: `the sum of the odds of each horse in horses`, not a loop that fills a list.
- **A number changes with** `count goes up by 1`.

## When a line does not read

Run it (or `def-phrase read FILE`). The error names the line and one of these:

| The error says | Do |
|---|---|
| `cannot read this line without the resource `lib/lists`` | add `lib/lists` under `resources` |
| `cannot read this line without the resource `NAME from FILE`` | a name another file shares: add `NAME from FILE` under `resources` |
| `no word fits it, or it uses a name that is never set`, then `did you mean ...` | it lists the line as the phrases would write it (tried to read there first, or with the resource it needs): take it if it means what you meant, or look for another with `def-phrase find` |
| the same, with no suggestion | a name may be unset, or the phrase is not written the way any word is: `def-phrase find` the idea in other words |
| `does not take a whole number`, with `read as: ...` | the line was grouped another way than you meant: add parentheses where `read as` is wrong |
| `this line reads two ways: ..., and ...` | it shows both readings: write parentheses (or a comma) for the one you meant |
| `two words read this equally well: FILE:LINE and FILE:LINE` | two libraries define the same phrase: leave one resource out, or give the file its own word |

`def-phrase words FILE` lists what the file can write now, and `def-phrase read FILE` how each line was grouped.
`def-phrase check FILE` says what could be cleaner in the words the file defines.

## Habits that save runs

- Write a few lines, run them, then write more. One unknown phrase stops the whole file at the first line it cannot read.
- When a phrase fails, `find` the idea before trying another spelling: the library may have it as `VALUE as a number`, not `number of VALUE`.
- Keep a name apart from the words of phrases (see the card's traps): a name that is also a word makes `hand is bust` set `hand`.

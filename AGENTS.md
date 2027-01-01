# Writing def-phrase, for AI agents

This page is for writing programs. To add to the language itself, see
[def-phrase-lib](https://github.com/Pedram-A-Keyvani/def-phrase-lib/blob/main/AGENTS.md).

def-phrase is not in your training data, and a phrase that sounds right is often not a word. **Look the words up, and let the
compiler tell you what is wrong.**

## 1. Read, once

1. [The card](CARD.md): the language on one page.
2. `def-phrase index --models > PHRASES.md`: how the language works, then every phrase, with what it does, an example, the kinds it
   takes and the resource that brings it.
3. A sample, to copy its shape. [black-jack](black-jack/black-jack.def) is the fullest.

## 2. Draft

| To write | Use |
|---|---|
| a whole program | `def-phrase plan "ask for the weight and the height. say the weight divided by the height squared"` |
| one sentence | `def-phrase find "add 3 to the list and then say the sum of the list"` |
| the body of a word | `def-phrase plan` with the `def` line, and the steps indented under it |
| the comment over a word | `def-phrase describe LINE FILE` |

- `plan` takes a step a sentence. `it` and `them` are the last thing named.
- A step no phrase says stays a comment, with the closest phrases, or becomes a new word to describe.
- Read what they write before you take it: they match words, not what you meant.
- `find`, `plan`, `describe` and `problems` take `--json`.

## 3. Write

- **Take the phrase as listed.** `the sum of nums`, not `sum nums`.
- **Say it as the card does**, not as another language would:

  | Not | But |
  |---|---|
  | a chain of `if` for one value | rules: `"bust" when the total of HAND > 21; otherwise "fine".` |
  | the same step before and in a loop | `until it ...` after it |
  | a table built by hand | a thing: `a horse has name and odds` |
  | a loop that fills a list | `the odds of each horse in horses` |
  | `math.sqrt(...)` | `√(a² + b²)` |

- **End each sentence with a dot.** What belongs to one comes after its `?` or `:`. `;` is only between rules.
- **Put sentences that belong together on one line or in one paragraph**, with an empty line between paragraphs.
- **End the file with its `resources`**, `lib/grammar` always among them. A file does not get those of the files it uses.
- **Keep `def` out of the story.** Words go in chapters, a folder for each subject, each with a comment and an `Example:` over it.
- **Brackets are for formulas only.** Elsewhere name a part, `..., where part is ...`, or close it with a comma. A text holds values: `"You have {chips} chips."`.
- **Keep names apart from the words of phrases.**

## 4. Run, a few sentences at a time

One sentence that does not read stops the whole file. `def-phrase problems FILE` says the first:

| The error says | Do |
|---|---|
| `this sentence has no end` | put a `.` after it, or a `:` when something belongs to it |
| `a program starts at the top of its file, and its words come under it` | put the sentence above the first `def` |
| `cannot read this sentence without the resource `lib/lists`` | add `lib/lists` under `resources` |
| `cannot read this sentence without the resource `NAME from FILE`` | a name another file shares: add `NAME from FILE` under `resources` |
| `no word fits it, or it uses a name that is never set`, then `did you mean ...` | it lists the sentence as the phrases would write it (tried to read there first, or with the resource it needs): take it if it means what you meant, or look for another with `def-phrase find` |
| the same, with no suggestion | a name may be unset, or the phrase is not written the way any word is: `def-phrase find` the idea in other words |
| `does not take a whole number`, with `read as: ...` | the sentence was grouped another way than you meant: say the part that `read as` has wrong by a name, `..., where part is ...` |
| `this sentence reads two ways: ..., and ...` | it shows both readings: name a part after `where`, or close one with a comma, for the one you meant |
| `two words read this equally well: FILE:LINE and FILE:LINE` | two libraries define the same phrase: leave one resource out, or give the file its own word |

When a phrase fails, `find` the idea before you try another spelling.

## 5. Finish

A program that runs is not finished. It is when it has all of these:

- [ ] **Chapters:** the story has no `def`; each word is in the folder of its subject.
- [ ] **Comments:** one at the top of each file, and one over each `def`, with an `Example:`.
- [ ] **Needs and `Proofs:`:** a word says what it needs, and what always holds of what it gives.
- [ ] `def-phrase check FILE` says `0 findings`.
- [ ] `def-phrase proofs FILE` says `all proven`.

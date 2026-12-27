# def-phrase-sample

**Code like a story**: what that asks of a program is in the [manifesto](https://github.com/Pedram-A-Keyvani/def-phrase/blob/main/MANIFESTO.md), and these are programs told so.

Sample programs in def-phrase, for the compiler in
[def-phrase](https://github.com/Pedram-A-Keyvani/def-phrase) and the words in
[def-phrase-lib](https://github.com/Pedram-A-Keyvani/def-phrase-lib).

How an app is written, with the words of the library, is in the [guide](GUIDE.md), and the language on one page in the [card](CARD.md). An AI writing def-phrase should start with [AI.md](AI.md). An AI agent working in this folder, Copilot's agent mode or Claude Code, finds three skills for it in `.github/skills` and `.claude/skills` (`write-def-phrase`, `new-word`, `fix-problems`), the ones the editor's **def-phrase: Add the skills to this folder** puts in a folder. To start a program, say what it does in plain words: `def-phrase plan "ask for a name. say hello and the name"` writes it as phrases.

| Sample | Shows |
|---|---|
| `hello-world/` | the smallest program: `say "Hello world!"` |
| `black-jack/` | blackjack against the dealer, for chips: the program tells the game from the first bet to the last, in the words of its chapters `game` and `cards`; rules (`VALUE when QUESTION.`), a result with its parts (`a result has news and odds`), and asking `until it fits` |
| `bmi/` | a story and its chapter `body-mass`, which the website uses too, questions inside a word, and what to say when `it did not work?` |
| `times-table/` | a loop, and text joined with a formula |
| `fibonacci/` | one number found two ways: as it is told, by a word that calls itself, and by a formula, `((φⁿ - ψⁿ) ÷ √5) rounded` |
| `primes/` | work in parallel (resource `lib/parallel`): primes counted up to eight limits, each part in a process of its own, and `find … in parallel where`; on four cores it takes 91 ms, against 229 ms one after another |
| `website/` | a web server and a single page app, with its own words in the chapters `answers`, `page`, `views`, `server` and `languages`, and one of `bmi` |
| `benchmarks/` | the programs that measure speed: numbers, recursion, lists, text and JSON |

## Running a sample

[Install def-phrase](https://github.com/Pedram-A-Keyvani/def-phrase#install), one line on a Mac, Linux or Windows, and get the samples:

```console
git clone https://github.com/Pedram-A-Keyvani/def-phrase-sample.git
```

Every sample is an app: a story, `NAME/NAME.def`, its chapters, a folder each, and a `package.txt` that lists the chapters it takes of
[def-phrase-lib](https://github.com/Pedram-A-Keyvani/def-phrase-lib), the words of the language. Fetch them once for each sample. A command takes the sample's folder, or none to use
the folder you are in, whose `package.txt` says which file the program starts in (`start`):

```console
def-phrase install hello-world      # from def-phrase-sample
def-phrase run hello-world

cd bmi                           # or from inside the sample
def-phrase install
def-phrase run
def-phrase build . bmi-app
```

A benchmark reads its size, or its text, from the input:

```console
def-phrase install benchmarks
def-phrase build benchmarks/fib.def fib-app
echo 35 | ./fib-app
```

`words`, `count` and `letter` read words joined by spaces; `text` and `replace` read words joined
by `, `. `json` reads words too, and is fairer with some that hold quotes, backslashes,
tabs or letters past ASCII, as JSON writes those differently. A text of a million words, for example:

```console
python3 -c "print(', '.join('w%d' % (i % 1000) for i in range(1000000)))" | ./text-app
```

### Against other languages

`benchmarks/compare/` has each benchmark in C, Rust, Go, JavaScript and Python: the same steps as
the def-phrase program, written the usual way in each language, with its standard library only.
Every program prints the same lines as the def-phrase one for the same input, or the script stops.

```console
def-phrase install benchmarks
python3 benchmarks/compare/run.py            # --small checks the outputs in a second
```

A time is the fastest of 5 runs; the memory is the most a run held. On 4 cores of a 2.1 GHz Xeon,
with gcc 13.3 (`-O3`), rustc 1.97 (`-C opt-level=3`), Go 1.24, Node 22 and Python 3.13, against C:

| Benchmark | Input | def-phrase | C | Rust | Go | JavaScript | Python |
|---|---|---|---|---|---|---|---|
| `fib` | 38 | 0.143 s (2.2×), 2 MB | 0.066 s, 2 MB | 0.110 s (1.7×), 2 MB | 0.226 s (3.4×), 2 MB | 0.400 s (6.0×), 40 MB | 4.112 s (62×), 11 MB |
| `loop` | 300 million | 0.179 s (0.8×), 2 MB | 0.211 s, 2 MB | 0.412 s (2.0×), 2 MB | 0.204 s (1.0×), 2 MB | 0.349 s (1.7×), 39 MB | 27.911 s (133×), 11 MB |
| `list` | 20 million | 0.105 s (1.4×), 155 MB | 0.074 s, 154 MB | 0.104 s (1.4×), 155 MB | 0.591 s (7.9×), 712 MB | 0.569 s (7.6×), 521 MB | 1.430 s (19×), 776 MB |
| `words` | 5 million words | 0.088 s (1.1×), 68 MB | 0.081 s, 101 MB | 0.090 s (1.1×), 102 MB | 0.150 s (1.9×), 126 MB | 0.872 s (11×), 479 MB | 0.582 s (7.2×), 314 MB |
| `count` | 5 million words | 0.098 s (1.1×), 48 MB | 0.089 s, 101 MB | 0.105 s (1.2×), 25 MB | 0.184 s (2.1×), 126 MB | 1.068 s (12×), 477 MB | 0.699 s (7.8×), 314 MB |
| `letter` | 5 million words | 0.123 s (1.1×), 48 MB | 0.113 s, 101 MB | 0.075 s (0.7×), 25 MB | 0.182 s (1.6×), 126 MB | 0.958 s (8.5×), 479 MB | 0.847 s (7.5×), 314 MB |
| `text` | 5 million words | 0.136 s (0.9×), 104 MB | 0.154 s, 139 MB | 0.165 s (1.1×), 139 MB | 0.240 s (1.6×), 169 MB | 2.321 s (15×), 889 MB | 0.583 s (3.8×), 611 MB |
| `replace` | 5 million words | 0.080 s (1.0×), 63 MB | 0.078 s, 63 MB | 0.076 s (1.0×), 63 MB | 0.115 s (1.5×), 93 MB | 0.965 s (12×), 550 MB | 0.123 s (1.6×), 78 MB |
| `json` | 1 million words | 0.154 s (1.5×), 112 MB | 0.105 s, 63 MB | 0.202 s (1.9×), 229 MB | 0.544 s (5.2×), 485 MB | 1.479 s (14×), 467 MB | 0.446 s (4.2×), 314 MB |

What the numbers do not show:

- def-phrase checks every `+`, `-` and `*` of whole numbers for overflow, unless it can tell the
  result is small; C, Go and Rust (built for speed) let it wrap silently.
- C has no table, so `count.c` has its own; Python's `json` is written in C; JavaScript, Go, Rust
  and C write the JSON by hand, because their own JSON writers escape other letters.
- The times include starting the program: about 30 ms for Node and 15 ms for Python.
- Every row is from library v0.43.0, in one run. On this machine a time moves by up to a third
  from one run to another, for C as for the others: C's `list` took 0.074 s in this run and
  0.101 s in another. Before v0.43.0: v0.16.0 runs every one in as many
  instructions as v0.14.0 or fewer: `letter` 40% fewer, `json` 5%, `words` 5%, `replace` 3%,
  `text` 1%. v0.17.0 to v0.35.0 change only `def-phrase find`, `plan`, `describe`, `help`, `index`, the messages, the comments,
  comparisons in words (`is more than`), new words (`square root of`, `to the power of`) and
  formulas in a file of their own (resource `lib/formulas`), the flags `[NAME has its name]` and
  `[ITEM is its name]` in place of `naming` and `[ITEM as written]`,
  and build the same program for every benchmark as v0.16.0: from v0.27.0 its C also holds the
  new words, unused. v0.36.0 moves C the library shared into words of its own. v0.37.0 adds
  `an empty list`, `an empty text` and `a new table`, and versions of `for each`, `count of`,
  `#`, `sum of` and `largest of` for a list of whole numbers. With the compiler as it is now, on
  small inputs, `count` runs 17% fewer instructions, `letter` 28% fewer, `json` 4% fewer, `list`
  3% more, and the rest as many: `list` has one padding instruction in a loop one instruction
  shorter, and takes about 10% less time. v0.38.0 adds `the number TEXT holds` and keeps one
  version of `count of` for every list; `words` runs 0.45% more instructions, in the same time,
  and the rest as with v0.37.0. v0.39.0 writes `random number between` and the compiler's records
  in def-phrase, and builds the same program for every benchmark as v0.38.0. v0.40.0 says
  `[indented BODY]` for `[block BODY]`, which is all the compiler now reads, adds `lib/parallel`, and
  builds the same program for every benchmark again. v0.41.0 adds `VALUE as a text`, which gives a
  text as it is, with nothing copied, where `"" VALUE` copied it, and builds the same program again. v0.42.0 adds each library's standard find index: `find` and `plan` rank their phrases from `find.index`, written by `def-phrase index --write`. v0.43.0 writes in def-phrase the words that were C, over a text that grows where it is and
  the flag `[ITEM is changed]`, for a def that sets the name it is given. Against v0.35.0, on
  small inputs, `count` runs 17% fewer instructions, `letter` 21% fewer, `json` 88% more,
  `text` 25% more, `replace` 20% more, `list` 3% more (a padding instruction in its loop, in the
  same time), `fib` 1% more and the rest as many. The compiler now wants spaces around a sign between two numbers: `3 * 4`, not `3*4`. v0.44.0
  reads the words as a journal says them: `the sum of`, `the first item of`, `a random number
  between`, `a line break`, `put together` and `is empty`, and keeps the steps of its own words
  (`[own]`) out of programs and `find`. `text` now runs 23% more than v0.35.0 and `words` 2% more
  (the same C less one wrapper, laid out differently by the C compiler, in the same time). v0.45.0
  needs def-phrase v0.45.0, and builds the same program for every benchmark. v0.46.0
  adds `NAME is always VALUE`, needs def-phrase v0.46.0, and builds the same program again. v0.47.0 needs
  def-phrase v0.47.0, and builds the same program again. v0.47.1 runs on a Mac, and builds the same
  program again, over a runtime that takes memory for the parts of texts 2 MB at a time, not 3. v0.48.1
  runs on Windows, and every benchmark takes as long as with v0.47.1. v0.49.0 has what a file
  uses under `resources`, at its end, needs def-phrase v0.49.0, and builds the same program again. v0.50.0 tells trouble as a story does,
  with `it did not work?` and `give up because` in place of `fail with`, and needs def-phrase v0.50.0; v0.50.1
  lets `find` and `plan` write them. v0.51.0 tells choices as rules (`VALUE when QUESTION.`), a line done again as
  `until it ...`, a list of one for each as `each ... in`, and a thing by its parts (`a result has news and odds`), and needs
  def-phrase v0.51.0. v0.52.0 denies a question in its own words (`HAND is not bust`, `PATHS does not contain PAGE`), and
  needs def-phrase v0.52.0. v0.53.0 writes formulas as mathematics does (`xⁿ`, `∛x`, `|x|`, `⌊x⌋`, `∑ items`), needs
  def-phrase v0.53.0, and every benchmark takes as long as with v0.52.0. v0.53.1 adds the MIT license, and changes no words.

## The website

```console
def-phrase install website          # from def-phrase-sample; inside website: def-phrase install
def-phrase run website              # inside website: def-phrase run
```

Then open http://localhost:8000; Ctrl+C stops it. It listens only to your own computer and
answers one request at a time. Its words are chapters of the app itself:

- `languages/`: `html`, `css` and `javascript`, which make a word of the text indented under it.
  Blank lines, and comments, are left out of it.
- `server/`: waiting for a request, reading `?name=...`, and answering. Only the network is
  C (listen, wait for a visitor, write, close); reading the request, `%`-decoding and the
  answer's header are def-phrase. What is done with a request is written as cases, one line each
  (`VALUE when QUESTION.`): only `GET` is answered (other methods get 405), an address without
  `/` gets 400, a request longer than 8 KB gets 431, and `answers/` answers 404 for an
  address with no page or API.

- `views/`: a file for each view, with its HTML, style, script and data; `page/` puts them in one page.

The BMI is worked out by the chapter `body-mass` of the sample `bmi`: `bmi from ../bmi` in `website/package.txt`.

## License

[MIT](LICENSE)

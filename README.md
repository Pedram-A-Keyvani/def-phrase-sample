# def-phrase-sample

Sample programs in def-phrase, for the compiler in
[def-phrase](https://github.com/Pedram-A-Keyvani/def-phrase) and the words in
[def-phrase-lib](https://github.com/Pedram-A-Keyvani/def-phrase-lib).

How an app is written, with the words of the library, is in the [guide](GUIDE.md), and the language on one page in the [card](CARD.md). An AI writing def-phrase should start with [AI.md](AI.md). An AI agent working in this folder, Copilot's agent mode or Claude Code, finds three skills for it in `.github/skills` and `.claude/skills` (`write-def-phrase`, `new-word`, `fix-problems`), the ones the editor's **def-phrase: Add the skills to this folder** puts in a folder. To start a program, say what it does in plain words: `def-phrase plan "ask for a name. say hello and the name"` writes it as phrases.

| Sample | Shows |
|---|---|
| `hello-world/` | the smallest program: `say "Hello world!"` |
| `black-jack/` | blackjack against the dealer, for chips: a deck of cards in `cards.def`, cases that end a word (`finish with VALUE when QUESTION`), asking for moves |
| `bmi/` | a program in two files, and questions inside a word |
| `times-table/` | a loop, and text joined with math |
| `primes/` | work in parallel (`use lib/parallel`): primes counted up to eight limits, each part in a process of its own, and `find … in parallel where`; on four cores it takes 91 ms, against 229 ms one after another |
| `website/` | a web server and a single page app, with its own words in `server.def` and `languages/` |
| `benchmarks/` | the programs that measure speed: numbers, recursion, lists, text and JSON |

## Running a sample

Install the compiler (it needs Linux, `git`, `make` and `gcc`), and get the samples:

```console
git clone https://github.com/Pedram-A-Keyvani/def-phrase.git
git clone https://github.com/Pedram-A-Keyvani/def-phrase-sample.git
make -C def-phrase install
```

`~/.local/bin` must be on your PATH. Every sample is an app with a `package.txt` that lists
[def-phrase-lib](https://github.com/Pedram-A-Keyvani/def-phrase-lib), the words of the language, as its
only package. Fetch it once for each sample. A command takes the sample's folder, or none to use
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
| `fib` | 38 | 0.127 s (1.8×), 2 MB | 0.070 s, 2 MB | 0.113 s (1.6×), 2 MB | 0.212 s (3.0×), 2 MB | 0.417 s (6.0×), 40 MB | 4.309 s (62×), 11 MB |
| `loop` | 300 million | 0.174 s (0.8×), 2 MB | 0.217 s, 2 MB | 0.437 s (2.0×), 2 MB | 0.110 s (0.5×), 2 MB | 0.404 s (1.9×), 39 MB | 24.904 s (115×), 11 MB |
| `list` | 20 million | 0.100 s (1.0×), 156 MB | 0.105 s, 154 MB | 0.129 s (1.2×), 155 MB | 1.137 s (10.8×), 680 MB | 0.893 s (8.5×), 522 MB | 1.779 s (17×), 776 MB |
| `words` | 5 million words | 0.121 s (1.0×), 67 MB | 0.115 s, 101 MB | 0.144 s (1.3×), 102 MB | 0.236 s (2.1×), 126 MB | 1.208 s (10.5×), 479 MB | 0.680 s (5.9×), 314 MB |
| `count` | 5 million words | 0.134 s (1.1×), 48 MB | 0.110 s, 101 MB | 0.126 s (1.2×), 25 MB | 0.340 s (3.1×), 126 MB | 1.516 s (13.8×), 479 MB | 0.779 s (7.1×), 314 MB |
| `letter` | 5 million words | 0.141 s (1.5×), 48 MB | 0.133 s, 101 MB | 0.116 s (0.9×), 25 MB | 0.249 s (1.9×), 126 MB | 1.336 s (10.1×), 480 MB | 1.048 s (7.9×), 314 MB |
| `text` | 5 million words | 0.198 s (1.1×), 137 MB | 0.186 s, 139 MB | 0.209 s (1.1×), 139 MB | 0.387 s (2.1×), 169 MB | 3.168 s (17×), 889 MB | 0.808 s (4.3×), 611 MB |
| `replace` | 5 million words | 0.151 s (1.4×), 95 MB | 0.110 s, 62 MB | 0.107 s (1.0×), 63 MB | 0.239 s (2.2×), 93 MB | 1.362 s (12.4×), 550 MB | 0.208 s (1.9×), 78 MB |
| `json` | 1 million words | 0.123 s (1.2×), 111 MB | 0.115 s, 62 MB | 0.246 s (2.1×), 229 MB | 0.859 s (7.5×), 503 MB | 1.933 s (16.9×), 467 MB | 0.595 s (5.2×), 314 MB |

What the numbers do not show:

- def-phrase checks every `+`, `-` and `*` of whole numbers for overflow, unless it can tell the
  result is small; C, Go and Rust (built for speed) let it wrap silently.
- C has no table, so `count.c` has its own; Python's `json` is written in C; JavaScript, Go, Rust
  and C write the JSON by hand, because their own JSON writers escape other letters.
- The times include starting the program: about 30 ms for Node and 15 ms for Python.
- The `letter` and `json` rows of def-phrase are from library v0.16.0, whose `letter PLACE of`
  and `trimmed` read only what they need, and a def-phrase whose tables of one name are one small
  object, with their times against C from the same run; `count` and `words` are from v0.14.0, whose
  `words of` makes no list for a loop, and the rest from v0.11.0. v0.16.0 runs every one in as many
  instructions as v0.14.0 or fewer: `letter` 40% fewer, `json` 5%, `words` 5%, `replace` 3%,
  `text` 1%. v0.17.0 to v0.35.0 change only `def-phrase find`, `plan`, `describe`, `help`, `index`, the messages, the comments,
  comparisons in words (`is more than`), new words (`square root of`, `to the power of`) and
  formulas in a file of their own (`use lib/formulas`), the flags `[NAME has its name]` and
  `[ITEM is its name]` in place of `naming` and `[ITEM as written]`,
  and build the same program for every benchmark as v0.16.0: from v0.27.0 its C also holds the
  new words, unused. v0.36.0 moves C the library shared into words of its own. v0.37.0 adds
  `an empty list`, `an empty text` and `an empty table`, and versions of `for each`, `count of`,
  `#`, `sum of` and `largest of` for a list of whole numbers. With the compiler as it is now, on
  small inputs, `count` runs 17% fewer instructions, `letter` 28% fewer, `json` 4% fewer, `list`
  3% more, and the rest as many: `list` has one padding instruction in a loop one instruction
  shorter, and takes about 10% less time. v0.38.0 adds `the number TEXT holds` and keeps one
  version of `count of` for every list; `words` runs 0.45% more instructions, in the same time,
  and the rest as with v0.37.0. v0.39.0 writes `random number between` and the compiler's records
  in def-phrase, and builds the same program for every benchmark as v0.38.0. v0.40.0 says
  `[indented BODY]` for `[block BODY]`, which is all the compiler now reads, adds `use lib/parallel`, and
  builds the same program for every benchmark again. v0.41.0 adds `VALUE as a text`, which gives a
  text as it is, with nothing copied, where `"" VALUE` copied it, and builds the same program again. v0.42.0 adds each library's standard find index: `find` and `plan` rank their phrases from `find.index`, written by `def-phrase index --write`. The compiler now wants spaces around a sign between two numbers: `3 * 4`, not `3*4`.

## The website

```console
def-phrase install website          # from def-phrase-sample; inside website: def-phrase install
def-phrase run website              # inside website: def-phrase run
```

Then open http://localhost:8000; Ctrl+C stops it. It listens only to your own computer and
answers one request at a time. Its words are libraries of the app itself:

- `languages/`: `html`, `css` and `javascript`, which make a word of the text indented under it.
  Blank lines, and comments, are left out of it.
- `server.def`: waiting for a request, reading `?name=...`, and answering. Only the network is
  C (listen, wait for a visitor, write, close); reading the request, `%`-decoding and the
  answer's header are def-phrase. What is done with a request is written as cases, one line each
  (`finish with VALUE when QUESTION`): only `GET` is answered (other methods get 405), an address without
  `/` gets 400, a request longer than 8 KB gets 431, and `website.def` answers 404 for an
  address with no page or API.

They are the app's own files: a package of web words would be added with `def-phrase add`.

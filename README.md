# def-phrase-sample

Sample programs in def-lang, for the compiler in
[def-phrase](https://github.com/Pedram-A-Keyvani/def-phrase) and the words in
[def-phrase-lib](https://github.com/Pedram-A-Keyvani/def-phrase-lib).

How an app is written, with the words of the library, is in the [guide](GUIDE.md), and the language on one page in the [card](CARD.md). An AI writing def-lang should start with [AI.md](AI.md).

| Sample | Shows |
|---|---|
| `hello-world/` | the smallest program: `say "Hello world!"` |
| `black-jack/` | blackjack against the dealer, for chips: a deck of cards in `cards.def`, cases that end a word (`finish with VALUE when QUESTION`), asking for moves |
| `bmi/` | a program in two files, and questions inside a word |
| `times-table/` | a loop, and text joined with math |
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

## The website

```console
def-phrase install website          # from def-phrase-sample; inside website: def-phrase install
def-phrase run website              # inside website: def-phrase run
```

Then open http://localhost:8000; Ctrl+C stops it. It listens only to your own computer and
answers one request at a time. Its words are libraries of the app itself:

- `languages/`: `html`, `css` and `javascript`, which make a word of a block of text. Blank
  lines, and lines starting with `//`, are left out of the block.
- `server.def`: waiting for a request, reading `?name=...`, and answering. Only the network is
  C (listen, wait for a visitor, write, close); reading the request, `%`-decoding and the
  answer's header are def-lang. What is done with a request is written as cases, one line each
  (`finish with VALUE when QUESTION`): only `GET` is answered (other methods get 405), an address without
  `/` gets 400, a request longer than 8 KB gets 431, and `website.def` answers 404 for an
  address with no page or API.

They are the app's own files: a package of web words would be added with `def-phrase add`.

The samples as they were for the first def-lang, written in Python, are at the git tag
`python-samples`.

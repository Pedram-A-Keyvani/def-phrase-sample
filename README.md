# def-phrase-sample

**Code like a story**: programs told in [def-phrase](https://github.com/Pedram-A-Keyvani/def-phrase), from the smallest up.

**[See them all in color](https://github.com/Pedram-A-Keyvani/def-phrase-sample/tree/colors)**, as the editor shows them. This is the story of black-jack:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Pedram-A-Keyvani/def-phrase-sample/colors/black-jack/black-jack.def.dark.svg">
  <img alt="The code of black-jack.def" src="https://raw.githubusercontent.com/Pedram-A-Keyvani/def-phrase-sample/colors/black-jack/black-jack.def.light.svg">
</picture>

| Sample | Shows |
|---|---|
| [hello-world](hello-world/hello-world.def) | the smallest program |
| [times-table](times-table/times-table.def) | a loop, and text joined with a formula |
| [bmi](bmi/bmi.def) | a story with one chapter, rules, and `it did not work?` |
| [fibonacci](fibonacci/fibonacci.def) | one number found two ways: by a word that calls itself, and by a formula |
| [black-jack](black-jack/black-jack.def) | a whole game, told in the words of its chapters |
| [primes](primes/primes.def) | work in parallel |
| [website](website/README.md) | a web server and a page, with languages of its own |
| [benchmarks](benchmarks/README.md) | how fast it is, against C, Rust, Go, JavaScript and Python |

## Run one

[Install def-phrase](https://github.com/Pedram-A-Keyvani/def-phrase#install) first.

```console
git clone https://github.com/Pedram-A-Keyvani/def-phrase-sample.git
cd def-phrase-sample
def-phrase install hello-world
def-phrase run hello-world
```

`install` downloads the words a sample uses, once for each sample. `def-phrase build hello-world hello` makes it an app, `./hello`.

## Write your own

| Page | Read it |
|---|---|
| [GUIDE.md](GUIDE.md) | to learn the language, step by step |
| [CARD.md](CARD.md) | while you write: the language on one page |
| [AGENTS.md](AGENTS.md) | if you are an AI agent |

An AI agent working in this folder finds three skills, in `.claude/skills` and `.github/skills`. The editor's
**def-phrase: Add the skills to this folder** puts them in any other.

## License

[MIT](LICENSE)

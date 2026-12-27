# Benchmarks

Small programs that measure speed: numbers, recursion, lists, text and JSON.

## Against other languages

`benchmarks/compare/` has each benchmark in C, Rust, Go, JavaScript and Python: the same steps as
the def-phrase program, written the usual way in each language, with its standard library only.
Every program prints the same lines as the def-phrase one for the same input, or the script stops. With `--small` it only checks
that, in a second. Run both from the folder above.

```console
def-phrase install benchmarks
python3 benchmarks/compare/run.py
```

A time is the fastest of 5 runs; the memory is the most a run held. On 4 cores of a 2.1 GHz Xeon,
with gcc 13.3 (`-O3`), rustc 1.100 (`-C opt-level=3`), Go 1.27, Node 22 and Python 3.13, against C:

| Benchmark | Input | def-phrase | C | Rust | Go | JavaScript | Python |
|---|---|---|---|---|---|---|---|
| `fib` | 38 | 0.137 s (2.0×), 2 MB | 0.068 s, 2 MB | 0.112 s (1.7×), 2 MB | 0.217 s (3.2×), 2 MB | 0.405 s (6.0×), 40 MB | 4.225 s (63×), 11 MB |
| `loop` | 300 million | 0.182 s (0.8×), 2 MB | 0.214 s, 2 MB | 0.303 s (1.4×), 2 MB | 0.188 s (0.9×), 2 MB | 0.369 s (1.7×), 40 MB | 28.980 s (135×), 11 MB |
| `list` | 20 million | 0.100 s (1.1×), 155 MB | 0.095 s, 154 MB | 0.121 s (1.3×), 155 MB | 0.817 s (8.6×), 668 MB | 0.682 s (7.2×), 523 MB | 1.570 s (17×), 777 MB |
| `words` | 5 million words | 0.108 s (1.0×), 67 MB | 0.104 s, 101 MB | 0.113 s (1.1×), 102 MB | 0.220 s (2.1×), 127 MB | 1.048 s (10×), 482 MB | 0.678 s (6.5×), 315 MB |
| `count` | 5 million words | 0.110 s (1.0×), 48 MB | 0.114 s, 101 MB | 0.120 s (1.1×), 25 MB | 0.255 s (2.2×), 126 MB | 1.221 s (11×), 484 MB | 0.799 s (7.0×), 315 MB |
| `letter` | 5 million words | 0.137 s (1.0×), 48 MB | 0.135 s, 101 MB | 0.089 s (0.7×), 25 MB | 0.209 s (1.5×), 127 MB | 1.108 s (8.2×), 481 MB | 0.956 s (7.1×), 315 MB |
| `text` | 5 million words | 0.174 s (0.9×), 104 MB | 0.192 s, 139 MB | 0.215 s (1.1×), 139 MB | 0.301 s (1.6×), 169 MB | 2.602 s (14×), 891 MB | 0.740 s (3.9×), 611 MB |
| `replace` | 5 million words | 0.099 s (1.1×), 62 MB | 0.094 s, 62 MB | 0.092 s (1.0×), 63 MB | 0.175 s (1.9×), 93 MB | 1.144 s (12×), 551 MB | 0.137 s (1.5×), 72 MB |
| `json` | 1 million words | 0.188 s (1.6×), 111 MB | 0.119 s, 63 MB | 0.243 s (2.0×), 229 MB | 0.719 s (6.0×), 513 MB | 1.617 s (14×), 470 MB | 0.527 s (4.4×), 314 MB |

What the numbers do not show:

- def-phrase checks every `+`, `-` and `*` of whole numbers for overflow, unless it can tell the
  result is small; C, Go and Rust (built for speed) let it wrap silently.
- C has no table, so `count.c` has its own; Python's `json` is written in C; JavaScript, Go, Rust
  and C write the JSON by hand, because their own JSON writers escape other letters.
- The times include starting the program: about 30 ms for Node and 15 ms for Python.
- On this machine a time moves by up to a third from one run to another, for C as for the others.

What each version of the library did to these programs is in its
[changelog](https://github.com/Pedram-A-Keyvani/def-phrase-lib/blob/main/CHANGELOG.md).

## Run one

A benchmark reads its size, or its text, from the input:

```console
def-phrase install benchmarks
def-phrase build benchmarks/fib.def fib-app
echo 35 | ./fib-app
```

| Benchmark | Reads |
|---|---|
| `fib`, `loop`, `list` | a number |
| `words`, `count`, `letter`, `json` | words joined by spaces |
| `text`, `replace` | words joined by `, ` |

A text of a million words, for example:

```console
python3 -c "print(', '.join('w%d' % (i % 1000) for i in range(1000000)))" | ./text-app
```

#!/usr/bin/env python3
"""Times each benchmark in def-phrase and in the same program written in other languages.

    python3 benchmarks/compare/run.py [--runs N] [--only fib,loop] [--languages c,rust] [--small]

Every program reads the same input and must print the same lines as the def-phrase one, or the
script says so. A time is the fastest of N runs (5 unless --runs says; one, when the first takes
more than 10 seconds), and the memory the most any run held, as measure.c, which starts each run,
sees it. --small runs tiny inputs, to check the outputs quickly. It needs `def-phrase` on the PATH
(or DEF_PHRASE set to it) with the benchmarks' packages installed (`def-phrase install benchmarks`),
and skips any other language whose compiler is missing.
"""
import argparse, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
BENCHMARKS = os.path.dirname(HERE)

# name: (what it reads, how big)
INPUTS = {
    'fib': ('size', 38), 'loop': ('size', 300_000_000), 'list': ('size', 20_000_000),
    'words': ('words', 5_000_000), 'count': ('words', 5_000_000), 'letter': ('words', 5_000_000),
    'text': ('commas', 5_000_000), 'replace': ('commas', 5_000_000), 'json': ('json', 1_000_000),
}
SMALL = {'size': {'fib': 20, 'loop': 1000, 'list': 1000}, 'words': 2000, 'commas': 2000, 'json': 2000}

# words for json: plain ones, and some with quotes, backslashes or letters past ASCII
ODD = ['say"hi"', 'back\\slash', 'café', '日本', 'smile\U0001F600', 'bell\x07']


def make_input(kind, n):
    if kind == 'size':
        return f'{n}\n'
    if kind == 'words':
        return ' '.join(f'w{i % 1000}' for i in range(n)) + '\n'
    if kind == 'commas':
        return ', '.join(f'w{i % 1000}' for i in range(n)) + '\n'
    # json: words joined by spaces, with a tab now and then
    return ''.join((ODD[i % 60 // 10] if i % 10 == 0 else f'w{i % 1000}') + ('\t' if i % 7 == 0 else ' ')
                   for i in range(n)).rstrip() + '\n'


def tool(name, env=None):
    found = os.environ.get(env) if env else None
    return found or shutil.which(name)


LANGUAGES = {  # name: (file ending, the tool it needs, how to build, how to run)
    'def-phrase': ('.def', tool('def-phrase', 'DEF_PHRASE'),
                   lambda src, out: [tool('def-phrase', 'DEF_PHRASE'), 'build', src, out], lambda out: [out]),
    'c': ('.c', tool('gcc', 'CC'), lambda src, out: [tool('gcc', 'CC'), '-O3', '-o', out, src], lambda out: [out]),
    'rust': ('.rs', tool('rustc'), lambda src, out: ['rustc', '-C', 'opt-level=3', '--edition', '2021', '-o', out, src],
             lambda out: [out]),
    'go': ('.go', tool('go'), lambda src, out: ['go', 'build', '-o', out, src], lambda out: [out]),
    'javascript': ('.js', tool('node'), None, lambda src: ['node', src]),
    'python': ('.py', tool('python3'), None, lambda src: [sys.executable, '-I', src]),
}


def source(language, name):
    if language == 'def-phrase':
        return os.path.join(BENCHMARKS, name + '.def')
    return os.path.join(HERE, language, name + LANGUAGES[language][0])


def run_once(command, data, measure):
    """the output, the seconds it took and the most memory it held, in MB"""
    with tempfile.TemporaryFile() as given, tempfile.TemporaryFile() as said, \
            tempfile.NamedTemporaryFile('r') as measured:
        given.write(data.encode()), given.seek(0)
        done = subprocess.run([measure, measured.name] + command, stdin=given, stdout=said, stderr=subprocess.PIPE)
        if done.returncode:
            raise RuntimeError(f'{" ".join(command)} failed: {done.stderr.decode().strip()}')
        seconds, memory = measured.read().split()
        said.seek(0)
        output = said.read().decode()
    output = re.sub(r'^ *(size|data)\? ', '', output)  # what `give size` asks, before it reads
    return output, float(seconds), int(memory) / 1024


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('--runs', type=int, default=5)
    parser.add_argument('--only', default=','.join(INPUTS))
    parser.add_argument('--languages', default=','.join(LANGUAGES))
    parser.add_argument('--small', action='store_true')
    args = parser.parse_args()
    names = args.only.split(',')
    languages = [l for l in args.languages.split(',') if LANGUAGES[l][1] or print(f'no {l}: skipped', file=sys.stderr)]
    work = tempfile.mkdtemp(prefix='compare-')
    measure = os.path.join(work, 'measure')
    subprocess.run([tool('gcc', 'CC') or 'cc', '-O2', '-o', measure, os.path.join(HERE, 'measure.c')], check=True)
    commands = {}
    for language in languages:
        ending, _, build, run = LANGUAGES[language]
        for name in names:
            src = source(language, name)
            if not os.path.exists(src):
                continue
            if build:
                out = os.path.join(work, f'{name}-{language}')
                done = subprocess.run(build(src, out), capture_output=True, text=True, cwd=work)
                if done.returncode:
                    sys.exit(f'{src} does not build:\n{done.stdout}{done.stderr}')
                commands[name, language] = run(out)
            else:
                commands[name, language] = run(src)
    inputs = {}
    table = []
    for name in names:
        kind, n = INPUTS[name]
        if args.small:
            n = SMALL['size'][name] if kind == 'size' else SMALL[kind]
        data = inputs.setdefault((kind, n), make_input(kind, n))
        expected, row = None, {}
        for language in languages:
            if (name, language) not in commands:
                continue
            best, most = None, 0.0
            for _ in range(1 if args.small else args.runs):
                output, seconds, memory = run_once(commands[name, language], data, measure)
                if expected is None:
                    expected = output
                elif output != expected:
                    sys.exit(f'{name} in {language} says {output!r}, not {expected!r}')
                best = seconds if best is None else min(best, seconds)
                most = max(most, memory)
                if seconds > 10:
                    break
            row[language] = (best, most)
            print(f'{name:8} {language:11} {best:8.3f} s {most:8.1f} MB', file=sys.stderr)
        table.append((name, row))
    shutil.rmtree(work)
    if args.small:
        print('every output is the same')
        return
    shown = [l for l in languages if any(l in row for _, row in table)]
    print('| Benchmark | ' + ' | '.join(shown) + ' |')
    print('|---|' + '---|' * len(shown))
    for name, row in table:
        base = row.get('c', (None,))[0]
        cells = []
        for language in shown:
            if language not in row:
                cells.append('')
                continue
            seconds, memory = row[language]
            ratio = f' ({seconds / base:.1f}×)' if base and language != 'c' else ''
            cells.append(f'{seconds:.3f} s{ratio}, {memory:.0f} MB')
        print(f'| {name} | ' + ' | '.join(cells) + ' |')


if __name__ == '__main__':
    main()

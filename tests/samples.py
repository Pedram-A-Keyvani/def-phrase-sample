"""Every sample: `check` finds nothing in it, all of it is proven, it builds, and it says what it should. Every benchmark builds and
runs. The website is asked for its pages, by website.py.

python3 tests/samples.py [SAMPLE...]

It takes `def-phrase` from the PATH, or from DEF_PHRASE. With LIBRARY, a folder of def-phrase-lib, the samples use the
chapters there and not the versions they list: whether a library still fits them, before it is released."""
import concurrent.futures
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent.parent
COMPILER = os.environ.get("DEF_PHRASE", "def-phrase")
LIBRARY = os.environ.get("LIBRARY")
WORDS = " ".join(f"w{i * 7 % 1000},x" for i in range(4000)) + "\n"
# what each is given, and all or a part of what it says then
RUNS = {
    "hello-world": [("", "Hello world!\n")],
    "bmi": [("70\n175\n", "22.9"), ("70\n0\n", "I cannot tell your BMI: "), ("70\nx\n", "I cannot tell your BMI: ")],
    # the cards differ each time: any game ends, with as many chips as it says
    "black-jack": [("0\n", "You have 100 chips."), ("10\ns\n0\n0\n", "Dealer: ")],
    "fibonacci": [("", "Place 25 as it is told: 75025\nPlace 70 by the formula: 190392490709135\n")],
    "primes": [("", "20000: 2262 primes\n"), ("", "The first limit with more than 10000 primes up to it is 120000.\n")],
    "times-table": [("7\n", "6 × 7 = 42"), ("x\n", "There is no times table for that: ")],
    "lib-conflict": [("", "Combined: 1 + 2 = 3")],
    "website": [],
}
GIVEN = {"fib": "20\n", "loop": "3000\n", "list": "1000\n"}  # and the other benchmarks WORDS


def run(*command, given=""):
    done = subprocess.run(command, input=given, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8", timeout=300)
    return done.returncode, done.stdout


def wrong_in(name, samples, apps):
    """What is wrong in a sample: nothing, when it is right."""
    wrong = []

    def expect(what, right, said):
        if not right:
            wrong.append(f"{what}:\n{said}")

    sample, app = samples / name, apps / (name.replace("/", "-") + ".exe")
    benchmark = name.startswith("benchmarks/")
    if not benchmark:
        code, said = run(COMPILER, "check", sample)
        expect("check", code == 0 and "0 findings" in said, said)
        code, said = run(COMPILER, "proofs", sample)
        expect("proofs", code == 0 and "all proven" in said, said)
    code, said = run(COMPILER, "build", sample, app)
    expect("build", code == 0, said)
    if code:
        return wrong
    if benchmark:
        code, said = run(app, given=GIVEN.get(sample.stem, WORDS))
        expect("run", code == 0 and said.strip(), said)
    elif name == "website":
        code, said = run(sys.executable, HERE / "tests" / "website.py", app)
        expect("its pages", code == 0, said)
    for given, words in [] if benchmark else RUNS[name]:
        code, said = run(app, given=given)
        expect(f"given {given!r}, it does not say {words!r}", code == 0 and words in said, said)
    return wrong


def main():
    apps_there = sorted(file.parent.name for file in HERE.glob("*/package.txt") if file.parent.name != "benchmarks")
    untested = [name for name in apps_there if name not in RUNS]
    names = sys.argv[1:] or [name for name in apps_there if name in RUNS] + sorted(f"benchmarks/{file.name}" for file in HERE.glob("benchmarks/*.def"))
    with tempfile.TemporaryDirectory() as room:
        room = pathlib.Path(room)
        samples, apps = room / "samples", room / "apps"
        shutil.copytree(HERE, samples, ignore=shutil.ignore_patterns(".git"))
        apps.mkdir()
        for package in samples.glob("*/package.txt"):
            if LIBRARY:
                with package.open("a", encoding="utf-8") as file:
                    file.write(f"\nreplace github.com/Pedram-A-Keyvani/def-phrase-lib => {pathlib.Path(LIBRARY).resolve().as_posix()}\n")
        # one after another: they fetch the same chapters, and the first makes what the others use
        for folder in dict.fromkeys(name.split("/")[0] for name in names):
            code, said = run(COMPILER, "install", samples / folder)
            if code:
                sys.exit(f"FAILED {folder}: install\n{said}")
        run(COMPILER, "problems", samples / names[0])
        with concurrent.futures.ThreadPoolExecutor(os.cpu_count()) as side_by_side:
            found = list(side_by_side.map(lambda name: wrong_in(name, samples, apps), names))
    for name in untested:
        print(f"FAILED {name}: tests/samples.py does not say what it should say")
    for name, wrong in zip(names, found):
        print(f"FAILED {name}: " + "\n".join(wrong) if wrong else f"ok     {name}")
    failed = sum(map(bool, found)) + len(untested)
    print(f"{len(names) + len(untested)} samples, {failed} failed")
    sys.exit(failed > 0)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()

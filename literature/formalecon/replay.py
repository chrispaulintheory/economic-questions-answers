"""Replay L01-C1 and L01-C2 from a pinned Git object with Lean core."""
from itertools import combinations, permutations, product
from pathlib import Path
import subprocess
import sys
import tempfile

REV = '0747db1a64949b3b1d744fa76eb46898fca7d518'
SOURCE = 'book/lean/Rubinstein/Lecture01/Preferences.lean'
NAMES = ['strict_trans_indiff', 'indiff_trans_strict']


def replay(repo, lean):
    version = subprocess.check_output([lean, '--version'], text=True).strip()
    if 'version 4.31.0,' not in version:
        raise ValueError('Use Lean 4.31.0')
    src = subprocess.check_output(['git', '-C', repo, 'show', REV + ':' + SOURCE],
                                  text=True)
    if src != (Path(repo) / SOURCE).read_text():
        raise ValueError('Working file differs from pinned source')
    print(version)
    print(REV, SOURCE, 'lines 27-297')
    # Replace Mathlib's universe syntax. Keep the two proof bodies unchanged.
    fragment = '\n'.join(src.splitlines()[26:297]).replace('Type*', 'Type u')
    queries = ''.join(f'#check Preferences.{n}\n#print axioms Preferences.{n}\n'
                      for n in NAMES)
    code = f'universe u\n{fragment}\n{queries}end Rubinstein.Lecture01\n'
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / 'Replay.lean'
        path.write_text(code)
        run = subprocess.run([lean, str(path)], stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT, text=True)
        print(run.stdout, end='')
        run.check_returncode()
    for name in NAMES:
        expected = f"'Rubinstein.Lecture01.Preferences.{name}' depends on axioms: [propext]"
        if expected not in run.stdout.splitlines():
            raise RuntimeError('Unexpected dependencies for ' + name)


def check_three():
    # Each unordered pair reports a named winner or a tie, in either order.
    pairs = list(combinations('ABC', 2))
    triples = list(permutations('ABC'))
    valid = 0
    witnesses = [0, 0]
    for answers in product(*[(a, b, '=') for a, b in pairs]):
        f = {order: ans for pair, ans in zip(pairs, answers)
             for order in (pair, pair[::-1])}
        if any((f[x,y] == x and f[y,z] == y and f[x,z] != x) or
               (f[x,y] == f[y,z] == '=' and f[x,z] != '=')
               for x, y, z in triples):
            continue
        valid += 1
        for x, y, z in triples:
            for i, premise in enumerate([(x, '='), ('=', y)]):
                if (f[x,y], f[y,z]) == premise:
                    witnesses[i] += 1
                    if f[x,z] != x:
                        raise RuntimeError((f, x, y, z))
    if not all(witnesses):
        raise RuntimeError('No witnesses')
    print('Three alternatives, admissible tables:', valid)
    print('Ordered triples satisfying each antecedent across tables:', witnesses)
    print('Counterexamples among those triples: 0')


if __name__ == '__main__':
    replay(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 'lean')
    check_three()

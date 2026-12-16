#!/usr/bin/env python3
"""Replay selected claims in the illustrated guide. Python 3.9+, standard library.

Run from the repository root:
    python3 check_reading.py
    python3 check_reading.py --trace trace.txt

The first command reads only the matrix in the supplied archive. The endpoint
enumeration specializes Reports 00–15 to the recorded prefix through AS (37).
It takes the derived constraints in sections 3–7 of the block 38 worksheet as
inputs. It does not derive a prefix from scratch or test all possible rules.
The optional trace is the C++ decoder's --top 1 --trace stdout.
"""
import argparse
import ast
import re
from functools import lru_cache
from math import gcd, isqrt
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
ABC = "F U TH O R C G W H N I J EO P X S T B E M L NG OE D A AE Y IA EA".split()
PRIMES = [n for n in range(2, 3400) if all(n % d for d in range(2, isqrt(n)+1))]
GP = PRIMES[:29]


def require(condition, label):
    if not condition:
        raise ValueError(label)


def load_matrix():
    with ZipFile(ROOT / "liber_primus_decoder_cpp.zip") as archive:
        rows = archive.read("liber_primus_decoder/matrix.txt").decode().splitlines()
    require(len(rows) == 27 and all(len(row.split()) == 27 for row in rows), "Matrix size")
    return {(r, c): ABC.index(token.split("/")[0])
            for r, row in enumerate(rows, 1) for c, token in enumerate(row.split(), 1)}


def pos(cell):
    r, c = cell
    return (r - 1) * 27 + c


def turn(cell):
    r, c = cell
    return (c - 1) * 27 + 28 - r


@lru_cache(None)
def phi(n):
    require(n > 0, "Totients need positive input")
    return sum(gcd(i, n) == 1 for i in range(1, n+1))


@lru_cache(None)
def mu(n):
    require(n > 0, "Mobius needs positive input")
    result = 1
    for p in range(2, isqrt(n)+1):
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            result *= -1
    return -result if n > 1 else result


def weight(values):
    return sum(GP[v] for v in values)


def key_steps(raw, change_center):
    a, b, c = raw
    base = (a, phi(b) if change_center else b, c)
    signature = tuple(mu(phi(v)) for v in base)
    phase = sum(signature) % 3
    return base, signature, phase, base[phase:] + base[:phase]


def derive(raw, change_center):
    return key_steps(raw, change_center)[-1]


def recover_key(values, aligned):
    for source in (values, values[::-1]):
        for change in (False, True):
            base, sig, phase, key = key_steps(source, change)
            if key == aligned:
                return source, base, sig, phase
    raise ValueError(f"No valid key operation for {values} -> {aligned}")


def forecast(cells, total_phase, outer):
    # Reports 01 and 11. Mode changes every seven accumulated rotations.
    mode = (total_phase // 7) % 4
    positions = [pos(c) for c in cells]
    if mode in (1, 2):
        positions = [730-p for p in positions]
    bias = int(mode in (0, 2))
    phase = (bias + sum(map(mu, positions))) % 3
    left = min(cells, key=lambda p: (p[1], -p[0]))
    outer = (outer + mu(turn(left))) % 2
    middle = ((phase - 2*outer + 1) % 3) - 1
    return (outer, middle, outer)


def subtract(grid, cells, key):
    return tuple((grid[cell] - key[i % 3]) % 29 for i, cell in enumerate(cells))


def labels(values):
    return " ".join({5: "C/K", 15: "S/Z"}.get(i, ABC[i]) for i in values)


def opening(grid):
    # Reconstruct the opening from the landmark rules in research note 07.
    mirrors = []
    for r, c in grid:
        if c > 25:
            continue
        a, b, d = (grid[r, c+j] for j in range(3))
        if a == d and min(a, b) > 0 and (r, c+phi(b)) == (14, 14):
            mirrors.append((r, c))
    require(len(mirrors) == 1, "Unique mirror leading to the center")
    end = mirrors[0]
    starts = []
    for r, c in [(13, phi(13)), (phi(13), 13)]:
        for dr, dc in ((0, 1), (1, 0), (1, 1), (1, -1)):
            node = tuple((r+d*dr, c+d*dc) for d in (-1, 0, 1))
            h = grid[r, c]
            step = phi(h) + phi(phi(h))
            start = (node[0][0]+step*dr, node[0][1]+step*dc)
            if start in grid and pos(start) <= pos(end):
                starts.append((node, start))
    require(len(starts) == 1, "One of eight adjacent nodes")
    node, start = starts[0]
    first = tuple(p for p in grid if pos(start) <= pos(p) <= pos(end))
    mirror = tuple((end[0], end[1]+j) for j in range(3))
    last_page_cell = next(p for p in grid if pos(p) == 262)
    second = tuple((14, j) for j in range(14, last_page_cell[1]))
    r, c = mirror[1]
    third_node = tuple((28-r+i*phi(grid[r, c]), 28-c) for i in (-1, 0, 1))
    third = tuple((j, last_page_cell[1]) for j in range(14, last_page_cell[0]-1, -1))
    for node, cells, change in [(node, first, True), (mirror, second, True),
                                (third_node, third, False)]:
        key = derive(tuple(grid[p] for p in node), change)
        print(f"  {cells[0]} to {cells[-1]}   {labels(key)}   ->   {labels(subtract(grid, cells, key))}")
    # Report 01, first phase mode and starting outer value 0.
    next_phase = (1 + sum(mu(pos(p)) for p in first)) % 3
    outer = mu(turn(min(first, key=lambda p: (p[1], -p[0])))) % 2
    print(f"  Forecast for block 02: phase {next_phase}, outer value {outer}")


def sources(grid):
    # Block 38, sections 3, 5 and 7: vertical, odd radius, even row,
    # odd column, unequal outer runes, zero signature. Either reading order.
    for r in range(2, 28, 2):
        for c in range(1, 28, 2):
            for d in range(1, min(r-1, 27-r)+1, 2):
                cells = ((r-d, c), (r, c), (r+d, c))
                a, b, z = (grid[cell] for cell in cells)
                if min(a, b, z) < 1 or a == z:
                    continue
                for center in sorted({b, phi(b)}):
                    key = (a, center, z)
                    if any(mu(phi(v)) for v in key):
                        continue
                    yield cells, key
                    yield cells[::-1], key[::-1]


def segments():
    # Sections 4–5: downward, odd column, even final row. L = E.
    for c in range(1, 28, 2):
        for r in range(1, 27):
            dr, dc = abs(22-r), abs(1-c)
            if min(dr, dc, abs(dr-dc)) != 1:
                continue
            for end in range(r+1, 28):
                if end % 2 == 0 and mu(turn((end, c))) >= 0:
                    yield tuple((j, c) for j in range(r, end+1))


def compatible(center, start, end):
    # Report 10. All four GCDs must be squarefree.
    return all(mu(gcd(x, y)) != 0 for x, y in (
        (pos(center), pos(start)), (pos(center), pos(end)),
        (turn(center), 730-turn(end)), (pos(center), 730-pos(end))))


def endpoint(grid):
    # Fixed GO / DO / AS (35–37). No dictionary or target length.
    prior = [
        (((3, 16), (7, 20), (11, 24)), ((7, 2), (8, 1)), (26, 26, 6)),
        (((13, 1), (13, 11), (13, 21)), ((27, 1), (27, 2)), (5, 20, 25)),
        (((4, 14), (6, 16), (8, 18)), ((22, 2), (22, 1)), (14, 11, 16)),
    ]
    prefix = sum((subtract(grid, cells, key) for _, cells, key in prior), ())
    source_total = sum(pos(p) for node, _, _ in prior for p in node)
    nodes, paths = list(sources(grid)), list(segments())
    pool = []
    for node, key in nodes:
        for cells in paths:
            if compatible(node[1], cells[0], cells[-1]):
                output = subtract(grid, cells, key)
                g = weight(prefix) + weight(output)
                c = source_total + sum(map(pos, node)) + weight(key) + sum(prefix) + sum(output)
                pool.append((g, c, node, key, cells, output))
    print(f"  {len(nodes)} source/key choices, {len(paths)} segments, {len(pool):,} compatible assignments")
    ordinal = PRIMES.index(3301)+1
    print("  GP condition alone:", sum(g == ordinal for g, c, *_ in pool))
    print("  Position condition alone:", sum(c == 3301 for g, c, *_ in pool))
    joint = [row for row in pool if row[:2] == (ordinal, 3301)]
    print("  Both conditions:", len(joint))
    for g, c, node, key, cells, output in joint[:10]:
        print(f"  Source {node}, key {labels(key)}, cells {cells}")
        print(f"  Output {output} = {labels(output)}")
    require((len(nodes), len(paths), len(pool), len(joint)) == (350, 196, 21342, 1),
            "Counts differ from note 01")
    print("  Nearby primes with a joint match:",
          [PRIMES[i-1] for i in range(ordinal-5, ordinal+6)
           if any((g, c) == (i, PRIMES[i-1]) for g, c, *_ in pool)])


def verify_trace(grid, path):
    lines = path.read_text(encoding="utf-8").splitlines()
    rows = [re.fullmatch(r"(\d\d)\s+.*?\s+node=(.*)  cells=(.*)  key=(.*)  runes=(.*)", line)
            for line in lines]
    rows = [row for row in rows if row]
    require(len(rows) == 39, "Expected the top route only. Use --top 1 --trace.")
    decoded, visits, nodes = [], [], []
    forecast_sig, running = None, 0
    for i, row in enumerate(rows, 1):
        node, cells, key, out = map(ast.literal_eval, row.groups()[1:])
        require(i == int(row[1]), "Block order")
        values = tuple(grid[p] for p in node)
        _, _, sig, phase = recover_key(values, key)
        if forecast_sig is not None:
            require(sig == forecast_sig, f"Signature forecast failed at block {i}")
            require(not (running % 7 == 6 and phase == 2), f"Skipped threshold at {i}")
        running += phase
        forecast_sig = forecast(cells, running, sig[0])
        require(subtract(grid, cells, key) == out, f"Bad output at {i}")
        nodes.append(node)
        visits.extend(cells)
        decoded.append(out)
    print(f"  Checked {len(decoded)} key derivations, {len(decoded)-1} signature forecasts and {len(visits)} subtractions on {len(set(visits))} cells")
    require(tuple((c, r) for r, c in nodes[0]) == nodes[37], "Key reflection")
    gp = [weight(part) for part in decoded]
    print("  Opening four blocks, GP:", sum(gp[:4]))
    print("  Blocks 11–17, GP:", sum(gp[10:17]))
    print("  Blocks 35–38, GP:", sum(gp[34:38]))
    product = pos(nodes[0][0]) * grid[nodes[37][0]]
    print(f"  Opening product {product}. Shared GP {sum(gp[:38])}. Final GP {sum(gp)}.")
    other = subtract(grid, ((1, 24), (2, 25), (3, 26)), (2, 5, 21))
    print(f"  Alternate ending {other}. Alternate total {sum(gp[:38])+weight(other)}.")
    require(sum(gp) == product == 5360 and sum(gp[:38])+weight(other) == 5350, "GP totals")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trace", type=Path, help="Top-ranked decoder trace")
    args = parser.parse_args()
    grid = load_matrix()
    print("Opening reconstruction under the landmark assumptions of note 07")
    opening(grid)
    print("Block 38 after the recorded prefix, research note 01")
    endpoint(grid)
    if args.trace:
        print("Arithmetic on the supplied trace")
        verify_trace(grid, args.trace)

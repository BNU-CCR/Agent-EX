"""Reproduce the 2026-12-29 writing brief from the R7 aggregate tables only."""
import csv
import sys
from collections import defaultdict
from math import fsum, isclose
from pathlib import Path

ROOT = (Path(sys.argv[1]) if len(sys.argv) > 1 else
        Path(__file__).resolve().parents[1] / "2026-12-29-social-influence-analysis" / "tables")


def read(name):
    with (ROOT / (name + ".csv")).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def subset(rows, **filters):
    return [r for r in rows if all(r[k] == v for k, v in filters.items())]


def total(rows, col):
    return fsum(float(r[col]) for r in rows)


def share(rows, col="G"):
    return total(subset(rows, path="in"), col) / total(rows, col)


def runs(rows):
    groups = defaultdict(list)
    for r in rows:
        groups[tuple(r[k] for k in ("model", "topic_key", "matched_seed", "A", "network"))].append(r)
    assert len(groups) == 48
    return groups.values()


def rates(rows):
    n, moves = total(rows, "n"), total(rows, "moves")
    cross = total([r for r in rows if r["path"].startswith("cross_")], "moves")
    return (int(n), int(moves), int(total(subset(rows, path="in"), "moves")),
            f"{moves/n:.2%}", f"{share(rows, 'moves'):.2%}", f"{share(rows, 'n'):.2%}",
            f"{cross/moves:.2%}", f"{share(rows):.2%}")


joint = read("core_joint")
starts = read("core_start_stage")
for data in (joint, starts):
    assert total(data, "n") == 1440000 and total(data, "moves") == 29137
    assert isclose(total(data, "G"), 163.702240, abs_tol=1e-8)
    assert isclose(total(data, "D"), 139.700936, abs_tol=1e-8)
by_run = runs(joint)
print("All, original-side moderation share of gross contraction", f"{share(joint):.2%}")
assert all(share(g) > .5 for g in by_run)
for stage in "123":
    z = subset(joint, stage=stage)
    print("Stage", stage, "moderation, to midpoint, crossing")
    for paths in (("in",), ("to_mid",), ("cross_in", "cross_equal", "cross_out")):
        part = total([r for r in z if r["path"] in paths], "G")
        print(f"{part / total(z, 'G'):.2%}")
assert all(share(subset(g, stage="1")) > share(subset(g, stage="3")) for g in by_run)
parts = read("core_start_parts")
for start in ("1", "2"):
    z = subset(parts, part="B", start=start)
    assert len(z) == 48 and all(float(r["G"]) > .5 * float(r["G_all"]) for r in z)
    print("Start group", start, f"{total(z, 'G') / total(z, 'G_all'):.2%}")
print("Opportunities, moves, moderation, move rate, moderation/moves, moderation/n, crossing/moves, G share")
for name in ("opposite", "two_sides", "milder"):
    print(name, rates(subset(joint, stance=name)))
    print(name, "2/6", rates(subset(starts, stance=name, start="2")))
for col in ("moves", "G", "n"):
    wins = sum(share(subset(g, stance="two_sides"), col) > share(subset(g, stance="opposite"), col)
               for g in by_run)
    print("Two sides > opposite for", col, wins, "of 48")
for variant in ("main", "changed"):
    row, = subset(read("perm_summary"), scope="all", weighting="event", metric="closer", variant=variant)
    print(variant, row["actual"], row["expected"], row["delta_pp"], row["positive"])
for r in subset(read("sem_sample"), target="reverse", scope="path", history="0"):
    print(r["key"], r["hits"], r["n"], f'{float(r["actual"]):.2%}', f'{float(r["fake"]):.2%}')

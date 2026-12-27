"""Print descriptive checks from the three published common-panel tables."""
import csv
from pathlib import Path
from statistics import mean

SOURCE = Path(__file__).resolve().parents[1] / "2026-12-10-phase1-round2" / "evidence"


def rows(name):
    with (SOURCE / f"{name}.csv").open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def summary(label, values):
    print(f"{label}: mean={mean(values):+.5f}, "
          f"positive={sum(x > 0 for x in values)}, "
          f"negative={sum(x < 0 for x in values)}, n={len(values)}")


def review(model):
    endpoints = rows("common_panel_endpoint")
    data = {(r["topic_key"], r["matched_seed"], r["cell_id"], r["metric"]):
            float(r[f"{model.lower()}_R60"]) for r in endpoints}
    pairs = sorted({(t, s) for t, s, _, _ in data})
    topics = sorted({t for t, s in pairs})
    assert len(data) == len(endpoints) == 252 and len(topics) == 3
    assert all(sum(t == topic for t, s in pairs) == 2 for topic in topics)

    def value(pair, a, b, metric="variance"):
        return data[pair[0], pair[1], f"SIS-A{a}-B{b}", metric]

    def cue(pair, b):
        return value(pair, 1, b) - value(pair, 0, b)

    print(model)
    for metric in ("variance", "entropy", "abs_extremity"):
        summary(metric + " vs B0", [value(p, a, b, metric) - value(p, a, 0, metric)
                                   for p in pairs for a in (0, 1) for b in (1, 2)])
    for b in (0, 1, 2):
        summary(f"A1-A0 in B{b}", [cue(p, b) for p in pairs])
        if b:
            summary(f"cue contrast B{b}-B0", [cue(p, b) - cue(p, 0) for p in pairs])
    summary("cue contrast B2-B1", [cue(p, 2) - cue(p, 1) for p in pairs])
    for topic in [None, *topics]:
        subset = [p for p in pairs if topic is None or p[0] == topic]
        summary(f"{topic or 'all'} B2-B1 variance",
                [value(p, a, 2) - value(p, a, 1) for p in subset for a in (0, 1)])
        if topic:
            summary(f"{topic} B1 cue", [cue(p, 1) for p in subset])

    edges = [r for r in rows("network_pair_endpoint_summary")
             if r["model"] == model and r["panel"] == "D" and r["layer"] == "private_state"
             and r["metric"] == "excess_degree" and r["horizon"] == "60"]
    assert sorted(r["topic_key"] for r in edges) == topics
    assert all(int(r["matched_pairs"]) == 4 for r in edges)
    print("B2-B1 excess_degree (pp)", 100 * mean(float(r["mean_delta"]) for r in edges),
          "positive", sum(int(r["positive"]) for r in edges), "/ 12")

    exposure = {}
    for r in rows("exposure_paired_b2_minus_b1"):
        topic = r["topic_key"].replace("retirement-policy-support", "retirement")
        pair = topic, r["matched_seed"]
        if r["model"] == model and r["horizon"] == "60" and pair in pairs:
            key = pair, r["identity"]
            assert key not in exposure
            exposure[key] = r
    assert set(exposure) == {(p, f"SIS-A{a}") for p in pairs for a in (0, 1)}
    for col in ("cross_slot", "cross_receiver_equal"):
        summary("B2-B1 " + col, [float(r[col]) for r in exposure.values()])


if __name__ == "__main__":
    for name in ("Qwen", "Gemma"):
        review(name)

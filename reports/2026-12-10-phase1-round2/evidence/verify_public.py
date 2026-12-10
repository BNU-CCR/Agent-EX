"""Reconcile report anchors against the public aggregate tables only."""
import csv
import math
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PRIVATE = {"agent_id", "post_id", "event_id", "event_ordinal", "run_id",
           "graph_id", "source_agent_id", "recipient_id", "card", "pair_id",
           "actual_feed", "before_reason", "after_reason", "raw_response"}


def read(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as stream:
        table = csv.DictReader(stream)
        assert not PRIVATE.intersection(table.fieldnames), name
        rows = list(table)
        assert all(None not in row and None not in row.values() for row in rows), name
        return rows


def main():
    for path in ROOT.glob("*.csv"):
        read(path.name)
    gemma = read("gemma_r30_r60.csv")
    assert len(gemma) == 36
    assert Counter((r["E_sign"], r["variance_sign"]) for r in gemma
                   if not r["cell_id"].endswith("B0")) == {
        ("rise", "fall"): 12, ("rise", "rise"): 4, ("fall", "fall"): 7, ("flat", "fall"): 1}
    assert len(read("shape_grid.csv")) == 54
    network = [r for r in read("network_pair_endpoint_summary.csv")
               if (r["model"], r["topic_key"], r["panel"], r["horizon"], r["layer"])
               == ("Qwen", "gm-market-support", "D", "60", "private_state")]
    metrics = {r["metric"]: r for r in network}
    assert math.isclose(float(metrics["observed"]["mean_delta"]), -.039)
    assert round(float(metrics["excess_degree"]["mean_delta"]) * 100, 2) == 9.91
    assert int(metrics["excess_degree"]["positive"]) == 4
    pairs = read("exposure_paired_b2_minus_b1.csv")
    for model, count, slot, receiver in (("Qwen", 34, 24, 26), ("Gemma", 12, 5, 8)):
        group = [r for r in pairs if r["model"] == model]
        assert len(group) == count
        assert sum(float(r["cross_slot"]) < 0 for r in group) == slot
        assert sum(float(r["cross_receiver_equal"]) < 0 for r in group) == receiver
    reason = [r for r in read("../reason_matched_condition_means.csv")
              if r["topology"] == "1" and r["stance_changed"] == "0"]
    assert {r["model"]: round(100 * float(r["nfc_changed"]), 2) for r in reason} == {
        "Qwen": 6.58, "Gemma": 44.94}
    s14 = read("piao_s14_vector_digitized.csv")
    assert len(s14) == 40 and len(read("piao_fig1_trajectory.csv")) == 123
    assert {r["panel"]: float(r["dominant_camp_p"]) for r in s14
            if r["figure_time"] == "19"} == {"a": .76, "b": .79}
    for row in s14:
        mass = [float(row["p_k_" + i]) for i in ("plus_2", "plus_1", "0", "minus_1", "minus_2")]
        assert math.isclose(sum(mass), 1)
        assert math.isclose(sum(p * abs(x) for p, x in zip(mass, (1, .5, 0, -.5, -1))),
                            float(row["mean_abs_x"]))
    print("Public aggregate columns, counts and report anchors verified.")


if __name__ == "__main__":
    main()

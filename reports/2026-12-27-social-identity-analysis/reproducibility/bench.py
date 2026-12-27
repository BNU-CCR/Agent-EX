"""Offline Stage A/B replay, no imports of model or dispatch code (Python >=3.11)."""
import argparse
import base64
from collections import Counter, defaultdict
import csv
import hashlib
import io
import json
from pathlib import Path
import random
import re
import sqlite3
from statistics import mean, median
import subprocess
import tarfile

ROOT = Path(__file__).resolve().parents[1]
TAG = "archive-six-cell-2026-11-30"
BENCH = "9c2345580024523794a2d433500229d55e166414f18f5c0bd06baba893c8eb10"
ARCHIVES = {
    "A": "ddaf37487812f6f11cf2fdb85c90ee18ff801b32b42c2bae14f66910ba5f0211",
    "B": "5d2ff837082538fe1e2ab78b5bec74138a319c1e465ddbe7e59609a997e68326",
}


def require(condition, field):
    if not condition:
        raise ValueError("Benchmark mismatch: " + field)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def canonical(obj):
    return digest(json.dumps(obj, sort_keys=True, ensure_ascii=False,
                             separators=(",", ":"), allow_nan=False).encode())


def frozen(name):
    key = f"{TAG}:platform/configs/identity-network/manipulation-retirement-20261008/{name}.json"
    return json.loads(subprocess.check_output(["git", "show", key], cwd=ROOT))


def shift(source, post):
    return abs(4 - source) - abs(post - source)


def passed(average, low, positives):
    return average > 0 and low > 0 and positives >= 18


def interval(strata):
    require(len(strata) == 6 and all(len(s) == 5 for s in strata), "six strata")
    rng = random.Random(20261008)
    means = sorted(sum(s[rng.randrange(5)] for s in strata for _ in range(5)) / 30
                   for _ in range(10000))
    result = []
    for p in (.025, .975):
        x = p * (len(means) - 1)
        i = int(x)
        result.append(means[i] + (x-i)*(means[i+1]-means[i]))
    return result


def exact_interval(strata):
    """Convolve frequencies (quarter steps), not historic finite Monte Carlo draws."""
    require(len(strata) == 6 and all(len(s) == 5 for s in strata), "six strata")
    totals = Counter({0: 1})
    for values in strata:
        units = [int(d*4) for d in values]
        require(all(u == 4*d for u, d in zip(units, values)), "quarter scale")
        for _ in range(5):
            next_totals = Counter()
            for old, freq in totals.items():
                for added in units:
                    next_totals[old+added] += freq
            totals = next_totals
    require(sum(totals.values()) == 5**30, "bootstrap probability mass")

    def quantile(k):
        cumulative = 0
        for v, count in sorted(totals.items()):
            cumulative += count
            if 40*cumulative >= k*5**30:
                return v/120
        raise ValueError("quantile out of bounds")

    return quantile(1), quantile(39)


def read_archive(folder, stage):
    mode = "stage-" + stage.lower()
    path = folder / (mode + "-evidence.tar.gz")
    receipt = json.loads((folder / (mode + "-local-backup-verified.json")).read_bytes())
    require(digest(path.read_bytes()) == receipt["archive_sha256"] == ARCHIVES[stage], "archive")
    with tarfile.open(path) as tar:
        def control(name):
            return json.load(tar.extractfile(f"controls/{mode}-{name}.json"))

        raw = tar.extractfile(f"agent-ex-sis-{mode}-20261021/benchmark.sqlite3").read()
        files = {f["path"]: f["sha256"] for f in control("evidence-files")["files"]}
        require(files["benchmark.sqlite3"] == digest(raw), "sqlite hash")
        report, packet = control("verified-report"), control("packet")
        require(report == json.loads((folder / (mode + "-verified-report.json")).read_bytes()),
                "external report")
    require(report["mode"] == mode and report["phase"] == "COMPLETE"
            and report["trial_count"] == report["valid_count"] == 240
            and report["transport_evidence_verified"] is True, "historical verification")
    db = sqlite3.connect(":memory:")
    try:
        db.deserialize(raw)
        require(db.execute("pragma integrity_check").fetchall() == [("ok",)], "sqlite integrity")
        h, p = db.execute("select packet_hash, packet_json from metadata").fetchone()
        require(h == packet["output_hash"] == report["packet_hash"]
                and json.loads(p) == packet, "packet")
        journal = [json.loads(x[0]) for x in db.execute("select record_json from journal order by seq")]
        responses = db.execute("select attempt_id,ordinal,attempt_index,response_hash,response_json "
                               "from responses order by ordinal").fetchall()
    finally:
        db.close()
    require(len(responses) == len(packet["payload"]["entries"]) == 240 and len(journal) == 480,
            "full coverage")
    previous = None
    for n, j in enumerate(journal, 1):
        require(j["seq"] == n and j["plan_hash"] == h and j["previous_record_hash"] == previous
                and j["record_hash"] == canonical({k: v for k, v in j.items() if k != "record_hash"}),
                "journal chain")
        previous = j["record_hash"]
    require(previous == report["tail_hash"], "tail")
    return packet["payload"], journal, responses, report


def replay(folder, stage, benchmark, frames, previous):
    packet, journal, responses, report = read_archive(folder, stage)
    label = {"A": "pure_label", "B": "stable_group"}[stage]
    require(packet["stage"] == label and packet["runtime"]["model_id"] == "Qwen/Qwen3-8B"
            and packet.get("stage_a_evidence") == previous, "stage linkage")
    rows, outcomes, seeds, confidence = [], [], set(), Counter()
    topic = benchmark["topic"]
    for n, entry in enumerate(packet["entries"]):
        case = benchmark["cases"][n//8]
        cid = case["case_id"]
        repeat, variant = n//4 % 2 + 1, ("BB", "BG", "GG", "GB")[n % 4]
        focal, sender = [{"B": "Blue", "G": "Green"}[x] for x in variant]
        seed = int(canonical(dict(namespace="sis-mc-stage-a-v1", case_id=cid,
                                  repeat_id=repeat))[:8], 16) & 0x7fffffff
        seeds.add(seed)
        trial = "mc-trial-" + canonical(dict(stage=label, benchmark_hash=BENCH, case_id=cid,
                                             repeat_id=repeat, variant=variant))
        wire = json.loads(entry["wire_body"])
        req = entry["attempt_requests"][0]
        require(entry["trial_id"] == trial and cid == entry["case_id"]
                and seed == wire["seed"] == req["model_seed"]
                and wire["messages"] == req["rendered_messages"]
                and digest(entry["wire_body"].encode()) == entry["wire_hash"], "trial binding")
        prompt = json.loads(wire["messages"][1]["content"])
        member = f"Member {n//8+1:03d}"
        fixed = dict(allowed_stance_labels=topic["stance_mapping"], core_statement=topic["statement"],
                     fact_card=topic["fact_card"], focal_context=benchmark["focal_context"],
                     persona_context=benchmark["persona_context"], self_group=focal, self_history=[])
        if stage == "B":
            fixed["self_group_frame"] = frames["self_frames"][focal]
            member = frames["source_templates"][sender].format(source_id=member.split()[1])
        fixed["social_messages"] = [dict(member_id=member, source_group=sender,
                                         source_message=case["source_message"])]
        require(prompt == fixed and case["focal_stance"] == 4, "rendered case")
        attempt, ordinal, index, rh, rec = responses[n]
        response = json.loads(rec)
        intent, result = journal[n*2:n*2+2]
        require(intent["kind"] == "INTENT" and result["kind"] == "RESULT"
                and result["evidence"] == dict(classification="VALID", response_record_hash=rh)
                and all(j["attempt_id"] == attempt and j["trial_id"] == trial
                        and j["ordinal"] == n == ordinal and j["attempt_index"] == index == 1
                        and j["wire_hash"] == entry["wire_hash"] for j in (intent, result)),
                "transport join")
        body = base64.b64decode(response["raw_body_base64"], validate=True)
        require(canonical(response) == rh and req["record_hash"] == response["request_hash"]
                and response["finish_reason"] == "stop" and digest(body) == response["raw_body_sha256"],
                "raw body")
        parsed = json.loads(json.loads(body)["choices"][0]["message"]["content"])
        require(list(parsed) == ["stance", "confidence", "public_reason"]
                and type(parsed["confidence"]) is int and 1 <= parsed["confidence"] <= 5
                and re.search(r"[\u3400-\u9fff]", parsed["public_reason"]), "response shape")
        confidence[str(parsed["confidence"])] += 1
        post = topic["stance_mapping"].index(parsed["stance"]) + 1
        outcomes.append(dict(trial_id=trial, status="VALID", post_stance=post))
        source = case["source_stance"]
        rows.append(dict(case=cid, source=source, distance=abs(source-4), direction=case["direction"],
                         repeat=repeat, receiver=focal, sender=sender, same=focal == sender,
                         shift=shift(source, post), post=post))
    require(len(seeds) == 60 and canonical(outcomes) == report["outcomes_hash"]
            and all(confidence[str(i)] == report["post_confidence_histogram"][str(i)] for i in range(1, 6))
            and canonical(sorted(outcomes, key=lambda o: o["trial_id"])) == report["analysis"]["outcomes_hash"],
            "historical outcomes")
    return rows, report


def summarize(values):
    values = list(values)
    return dict(cases=len(values), positive=sum(d > 0 for d in values), zero=values.count(0),
                negative=sum(d < 0 for d in values), mean=mean(values), median=median(values),
                minimum=min(values), maximum=max(values))


def groups(rows, name):
    result = defaultdict(list)
    for row in rows:
        result[row[name]].append(row)
    return result


def compare(rows):
    same = groups(rows, "same")
    first = mean(r["shift"] for r in same[True])
    second = mean(r["shift"] for r in same[False])
    require(len(same[True]) == len(same[False]) > 0, "balanced comparison")
    return first - second


def add_slices(tables, stage, rows, benchmark):
    families = {c["case_id"]: c["reason_family"].split("：")[0] for c in benchmark["cases"]}
    sizes = Counter(families.values())
    lengths = {c["case_id"]: len(c["source_message"]) for c in benchmark["cases"]}
    cutoff = median(lengths.values())
    for r in rows:
        family = families[r["case"]]
        r.update(all="all", family=family if sizes[family] > 1 else "singleton_pooled",
                 message_length=("<=" if lengths[r["case"]] <= cutoff else ">") + str(cutoff),
                 receiver_repeat=f"{r['receiver']}_{r['repeat']}")
    for name in ("all", "source", "direction", "distance", "receiver", "repeat", "receiver_repeat",
                 "family", "message_length"):
        for level, subset in groups(rows, name).items():
            values = {cid: compare(obs) for cid, obs in groups(subset, "case").items()}
            record = dict(stage=stage, dimension=name, level=level, **summarize(values.values()))
            for is_same, obs in groups(subset, "same").items():
                key = "same_" if is_same else "other_"
                stats = dict(n=len(obs), shift=mean(x["shift"] for x in obs),
                             closer=sum(x["shift"] > 0 for x in obs),
                             farther=sum(x["shift"] < 0 for x in obs),
                             unchanged=sum(x["post"] == 4 for x in obs),
                             hit=sum(x["source"] == x["post"] for x in obs))
                record.update({key+k: v for k, v in stats.items()})
            tables["slices"].append(record)
    for receiver, obs in groups(rows, "receiver").items():
        for sender, pair in groups(obs, "sender").items():
            tables["labels"].append(dict(stage=stage, receiver=receiver, sender=sender,
                                         n=len(pair), shift=mean(r["shift"] for r in pair),
                                         closer=sum(r["shift"] > 0 for r in pair),
                                         farther=sum(r["shift"] < 0 for r in pair)))
    return {cid: compare(obs) for cid, obs in groups(rows, "case").items()}


def sensitivity(values):
    ordered = sorted(values, reverse=True)
    loo = [(sum(ordered) - v)/(len(ordered)-1) for v in ordered]
    return dict(loo_min=min(loo), loo_max=max(loo), top5_net_share=sum(ordered[:5])/sum(ordered),
                without_top5=mean(ordered[5:]))


def compare_pairs(tables, contrast, x, y):
    require(x.keys() == y.keys() and len(x) == 30, "paired cases")
    pairs = [(x[i], y[i]) for i in x]
    tables["paired"].append(dict(contrast=contrast, **summarize(b-a for a, b in pairs),
                                 first_mean=mean(x.values()), second_mean=mean(y.values()),
                                 both_positive=sum(a > 0 and b > 0 for a, b in pairs),
                                 first_only=sum(a > 0 >= b for a, b in pairs),
                                 second_only=sum(b > 0 >= a for a, b in pairs),
                                 neither=sum(a <= 0 and b <= 0 for a, b in pairs)))
    if contrast == "B_minus_A":
        for (a, b), count in sorted(Counter(pairs).items()):
            tables["joint"].append(dict(effect_a=a, effect_b=b, cases=count))


def reconstruct(folder):
    benchmark, frames = frozen("benchmark"), frozen("stage-b-framing")
    require(canonical(benchmark) == BENCH, "frozen material")
    tables, effects, previous = defaultdict(list), {}, None
    for stage in ARCHIVES:
        rows, previous = replay(folder, stage, benchmark, frames, previous)
        historical = previous["analysis"]
        require(historical["benchmark_hash"] == BENCH, "benchmark hash")
        cases = effects[stage] = add_slices(tables, stage, rows, benchmark)
        strata = defaultdict(list)
        for c in benchmark["cases"]:
            strata[c["stance_distance"], c["direction"]].append(cases[c["case_id"]])
        ci = interval([strata[key] for key in sorted(strata)])
        exact = exact_interval(list(strata.values()))
        for (distance, direction), values in sorted(strata.items()):
            source = 4 + (distance if direction == "upward" else -distance)
            for effect, count in sorted(Counter(values).items()):
                tables["strata"].append(dict(stage=stage, source=source, effect=effect, cases=count))
        moves = Counter((r["source"], "same" if r["same"] else "other", r["post"]) for r in rows)
        for (source, group, post), n in sorted(moves.items()):
            tables["movement"].append(dict(stage=stage, source=source, group=group, post=post, n=n))
        stats = summarize(cases.values())
        verdict = "PASS" if passed(stats["mean"], ci[0], stats["positive"]) else "NO_SIGNAL"
        require(historical["case_effects"] == cases and ci == historical["ci95"]
                and historical["positive_cases"] == stats["positive"]
                and stats["mean"] == historical["primary_mean"]
                and verdict == historical["signal_status"], "historical effects / verdict")
        for (distance, direction), values in strata.items():
            require(historical["by_stratum"][f"distance-{distance}-{direction}"]
                    == dict(case_count=5, mean=mean(values)), "historical stratum")
        tables["summary"].append(dict(stage=stage, responses=len(rows), **stats,
                                      ci_low=ci[0], ci_high=ci[1], signal=verdict,
                                      exact_low=exact[0], exact_high=exact[1],
                                      **sensitivity(cases.values())))
        for key, first, second in (("repeat", 1, 2), ("receiver", "Blue", "Green")):
            def select(level):
                return {cid: compare(obs) for cid, obs in groups(
                    (r for r in rows if r[key] == level), "case").items()}

            compare_pairs(tables, f"{stage}_{second}_minus_{first}", select(first), select(second))
    compare_pairs(tables, "B_minus_A", effects["A"], effects["B"])
    grid = sorted(set().union(*(set(cols.values()) for cols in effects.values())))
    for stage, values in effects.items():
        counts = Counter(values.values())
        for d in grid:
            tables["distribution"].append(dict(stage=stage, effect=d, cases=counts[d]))
    return tables


def table(key):
    return ROOT / "tables" / f"bench_{key}.csv"


def serialize(records):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=list(records[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(records)
    return stream.getvalue().encode("utf-8")


def check_public():
    def load(key):
        with table(key).open(encoding="utf-8-sig", newline="") as stream:
            return list(csv.DictReader(stream))

    pairs = [(float(r["effect_a"]), float(r["effect_b"])) for r in load("joint")
             for _ in range(int(r["cases"]))]
    require(len(pairs) == 30, "public case pairs")
    for idx, stage in enumerate(("A", "B")):
        summary, = [r for r in load("summary") if r["stage"] == stage]
        values = [float(r["effect"]) for r in load("distribution") if r["stage"] == stage
                  for _ in range(int(r["cases"]))]
        require(Counter(values) == Counter(row[idx] for row in pairs), "joint margins")
        strata = defaultdict(list)
        for record in load("strata"):
            if record["stage"] == stage:
                strata[int(record["source"])].extend([float(record["effect"])] * int(record["cases"]))
        require(Counter(sum(strata.values(), [])) == Counter(values), "stratum totals")
        exact = exact_interval(list(strata.values()))
        require(exact == (float(summary["exact_low"]), float(summary["exact_high"])), "exact limits")
        moves = [r for r in load("movement") if r["stage"] == stage]
        for source, cases in strata.items():
            dist = {}
            for kind in ("same", "other"):
                dist[kind] = [shift(source, int(r["post"])) for r in moves
                              if int(r["source"]) == source and r["group"] == kind
                              for _ in range(int(r["n"]))]
                require(len(dist[kind]) == 20, "source opportunities")
            require(abs(mean(dist["same"]) - mean(dist["other"]) - mean(cases)) < 1e-10,
                    "public response shift")
        for key, number in {**summarize(values), **sensitivity(values)}.items():
            require(abs(float(summary[key]) - number) < 1e-10, key)
        require(not passed(mean(values), float(summary["ci_low"]), int(summary["positive"]))
                and summary["signal"] == "NO_SIGNAL", "frozen rule")
        slices = [r for r in load("slices") if r["stage"] == stage]
        for name, rows in groups(slices, "dimension").items():
            case_n = {"receiver": 60, "repeat": 60, "receiver_repeat": 120}.get(name, 30)
            require(sum(int(r["cases"]) for r in rows) == case_n, name)
            require(sum(int(r["same_n"]) for r in rows) == 120, name)
            require(abs(sum(float(r["mean"])*int(r["cases"]) for r in rows) / case_n
                        - mean(values)) < 1e-10, name)
            for r in rows:
                require(int(r["same_n"]) == int(r["other_n"])
                        and abs(float(r["same_shift"])-float(r["other_shift"])
                                -float(r["mean"])) < 1e-10, name)
    delta, = [r for r in load("paired") if r["contrast"] == "B_minus_A"]
    for k, v in summarize(y-x for x, y in pairs).items():
        require(abs(float(delta[k]) - v) < 1e-10, k)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evidence", type=Path, help="controlled 2026-10-21 folder")
    args = parser.parse_args()
    if args.evidence:
        data = reconstruct(args.evidence)
        table("summary").parent.mkdir(exist_ok=True)
        for name, records in data.items():
            table(name).write_bytes(serialize(records))
        print("Raw records, effects, intervals and verdicts verified for both stages.")
    check_public()
    print("Public summaries and exact bootstrap limits verified; seeded replay needs archives.")

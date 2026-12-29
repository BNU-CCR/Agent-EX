"""RQ4: fixed-reference set changes. Only aggregates leave controlled storage."""
import gzip
import json
import sys
from functools import lru_cache
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OLD = ROOT.parent / "2026-12-29-social-influence-analysis"
SEM = ROOT.parent / "2026-12-27-semantic-reason-analysis"
sys.path.insert(0, str(SEM / "reproducibility"))
from claims import BOOK, extract
from sensitivity import cut
from analysis import move
from placebo import get_post
sys.path.pop(0)

PATHS = ["stay", "in", "out", "to_mid", "cross_in", "cross_equal", "cross_out", "from_mid"]
KINDS = ["empty", "same", "T", "neutral_in", "start_neutral", "O", "stronger", "M", "same_side_mix"]
MODES = ["v1", "strict", "context"]
REFS = ["pre", "post", "low", "high"]
META = ["version", "reference", "path", "contact", "x", "stage", "slots", "authors", "length", "ratio"]


def kind(x, levels):
    if not levels:
        return "empty"
    lo, hi = min(levels), max(levels)
    if lo == hi == x:
        return "same"
    if lo < 4 < hi:
        return "T"
    if lo == 4 or hi == 4:
        return "neutral_in"
    if x == 4:
        return "start_neutral"
    if (lo - 4)*(x - 4) < 0:
        return "O"
    if min(abs(lo-4), abs(hi-4)) > abs(x-4):
        return "stronger"
    if max(abs(lo-4), abs(hi-4)) < abs(x-4):
        return "M"
    return "same_side_mix"


def measure(before, after, posts, wrote, seen, side, high, low, different):
    """Bitsets are local to one topic. Posts are (bitset, author) pairs."""
    b, bl, bu = before
    a, al, au = after
    added, removed, retained = a & ~b, b & ~a, a & b
    pos, neg = (high, low) if side > 0 else (low, high) if side < 0 else (0, 0)
    old = b & pos
    keep = retained & pos
    new = added & neg
    shown = dup = 0
    for bits, _ in posts:
        dup |= shown & bits
        shown |= bits
    pool, any_hit = shown & ~b, added & shown
    hit = new & shown
    clean = hit & ~(wrote | seen)
    multi = dup & hit
    n = int.bit_count
    return dict(
        n=1, shown=bool(posts), ref=bool(side), shown_ref=bool(posts and side),
        pre=bool(b), post=bool(a), covered=bool(b and a), neither=not (a or b),
        coded_feed=bool(shown), candidate=bool(pool), opportunity=bool(pool & neg),
        pre_codes=n(b), post_codes=n(a), kept_codes=n(retained), added_codes=n(added),
        lost_codes=n(removed), retain=bool(retained), lose=bool(removed), add=bool(added),
        replace=bool(a and b and not retained), partial=bool(retained and added and removed),
        flat_swap=n(b)==n(a) and b!=a, reword=bool(a and a==b and different),
        exact=bool(a and not different), nonassert_pre=bool(bu), nonassert_post=bool(au),
        any_hit=bool(any_hit), any_clean=bool(any_hit & ~(wrote | seen)),
        any_match_codes=n(any_hit), any_seen_only=n(any_hit & seen & ~wrote),
        any_wrote_only=n(any_hit & wrote & ~seen), any_both=n(any_hit & wrote & seen),
        any_unseen=n(any_hit & ~(wrote | seen)), any_multi=bool(any_hit & dup),
        support_pre=bool(old), support_post=bool(a & pos), support_b=n(old), support_a=n(a & pos),
        keep=bool(keep), all_keep=bool(old and keep==old), kept_support_codes=n(keep),
        reverse_b=n(b & neg), reverse_a=n(a & neg), reverse_up=n(a & neg)>n(b & neg),
        reverse_down=n(a & neg)<n(b & neg), new=bool(new), new_codes=n(new),
        new_keep=bool(keep and new), turn=bool(old and not (a & pos) and new),
        turn_hit=bool(old and not (a & pos) and hit), turn_clean=bool(old and not (a & pos) and clean),
        hit=bool(hit), with_keep=bool(keep and hit), clean=bool(clean), clean_keep=bool(clean and keep),
        match_codes=n(hit), seen_only=n(hit & seen & ~wrote), wrote_only=n(hit & wrote & ~seen),
        both=n(hit & seen & wrote), unseen=n(clean), multislot=bool(multi),
        authors_multi=bool(multi and any(s&t&multi and u!=v for s,u in posts for t,v in posts)),
        limit_b=n(bl), limit_a=n(al), limit_up=n(al)>n(bl), limit_down=n(al)<n(bl),
        limit_new=bool(al & ~bl), limit_lost=bool(bl & ~al), limit_retained=bool(bl & al),
        limit_reverse_overlap=n(al & new))


METRICS = list(measure((0,0,0), (0,0,0), (), 0, 0, 0, 0, 0, False))


def replay(z):
    topic = z["topic"]
    book = BOOK["retirement" if topic == "retirement-policy-support" else topic]
    bit = {k: 1 << i for i,(k,*_) in enumerate(book)}
    high, low = [sum(bit[k] for k,d,*_ in book if d == side) for side in (1,-1)]

    def pack(info):
        return (sum(bit[k] for k in info),
                sum(bit[k] for k,v in info.items() if not v["direction"] or v["conditional"] or v["hedged"]),
                sum(bit[k] for k,v in info.items() if v["use"]!="assert"))

    @lru_cache(None)
    def code(s):
        raw = extract(topic, s)
        context = cut(s, topic) if raw else set()
        return pack(raw), pack(extract(topic, s, True)), pack({k:raw[k] for k in context})

    events = z["events"]
    fixed = [(code(e["b"]), code(e["a"])) for e in events]
    cut.cache_clear()
    state = {u:tuple(v) for u,v in z["initial"].items()}
    wrote, seen = dict.fromkeys(state,0), dict.fromkeys(state,0)
    rows = []
    for j, (e,(b,a)) in enumerate(zip(events, fixed)):
        x,y,u,f = e["x"],e["y"],e["u"],e["f"]
        assert state[u] == (x,e["b"]) and len(f)<=4
        state[u] = y,e["a"]
        assert len(set((s["u"],s["o"]) for s in f)) == len(f)
        for s in f:
            key = s["u"],s["o"]
            assert key[0]!=u and -1<=key[1]<j
            assert get_post(z,key,u)[:2] == (s["x"],s["t"])
        posts = [(code(s["t"]),s["u"]) for s in f]
        motion = move(x,y)
        references = (x-4,y-4,-1,1) if motion.startswith("cross") else (x-4,)
        ratio = len(e["a"])/max(1,len(e["b"]))
        desc = (PATHS.index(motion), KINDS.index(kind(x,[s["x"] for s in f])), x,
                1+(j>=5000)+(j>=15000), len(f), len(set(v for _,v in posts)),
                min(len(e["b"])//40,3), 0 if ratio<.8 else 2 if ratio>1.2 else 1)
        for i in range(len(MODES)):
            slots = [(t[i][0],v) for t,v in posts]
            for r,side in enumerate(references):
                m = measure(b[i], a[i], slots, wrote[u], seen[u], side, high, low, e["a"]!=e["b"])
                rows.append((i,r,*desc,*m.values()))
        wrote[u] |= b[0][0] | a[0][0]
        for t,_ in posts:
            seen[u] |= t[0][0]
    code.cache_clear()
    return np.asarray(rows, dtype=np.uint8)


def part(p):
    blob = p.read_bytes()
    checksum = sha256(blob).hexdigest()
    w = p.parent.parent
    assert checksum == (w / (p.name[:-8]+".sha256")).read_text().strip()
    z = json.loads(gzip.decompress(blob))
    assert len(z["events"]) == 30000 and len(z["initial"]) == 500
    data = replay(z)
    np.savez_compressed(w/"r8-arg"/(checksum+".npz"), data=data,
                        schema=META+METRICS, digest=sha256(Path(__file__).read_bytes()).hexdigest())
    return len(data)


def build(w, workers):
    files = sorted((w/"runs").glob("*B[12].json.gz"))
    assert len(files)==48
    (w/"r8-arg").mkdir(exist_ok=True)
    with ProcessPoolExecutor(workers) as pool:
        for i,_ in enumerate(pool.map(part, files), 1):
            print("verified runs:",i,flush=True)


if __name__ == "__main__":
    assert __debug__
    build(Path(sys.argv[1]), int(sys.argv[2]))

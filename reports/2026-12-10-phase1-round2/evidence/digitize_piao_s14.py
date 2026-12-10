"""Digitize the published vector graphic; no simulation or agent-level reconstruction."""

import argparse
import csv
import hashlib
import math
from collections import defaultdict
from pathlib import Path

import fitz


PDF_SHA256 = "d065c074a3e38f3bd09bbb68e5b976593142f41068008b46e37ec9f2f8719e00"
PALETTE = [
    (0.470, 0.588, 0.757),
    (0.741, 0.778, 0.845),
    (0.981, 0.962, 0.958),
    (0.882, 0.724, 0.715),
    (0.776, 0.469, 0.460),
]
PANELS = [
    ("a", "static", 124.582, 283.527),
    ("b", "random", 368.878, 527.823),
]
Y_TOP, Y_BOTTOM = 77.620, 225.670
N_TIME = 20
STATES = (2, 1, 0, -1, -2)  # Inferred from published Fig. 1's same palette and stack order.
METHOD = "publisher_pdf_vector_digitization"


def panel_rows(drawings, panel, condition, left, right):
    step = (right - left) / (N_TIME - 1)
    bands = []
    for rgb in PALETTE:
        paths = [
            d for d in drawings
            if d["type"] == "f"
            and all(abs(x - y) < 0.002 for x, y in zip(d["fill"], rgb))
            and abs(d["rect"].x0 - left) < 0.01
            and abs(d["rect"].x1 - right) < 0.01
            and d["rect"].y0 >= Y_TOP - 0.01
            and d["rect"].y1 <= Y_BOTTOM + 0.01
        ]
        if len(paths) != 1:
            raise ValueError(f"{panel}: expected 1 filled path of color {rgb}, got {len(paths)}")
        ys = defaultdict(list)
        for item in paths[0]["items"]:
            if item[0] != "l":
                raise ValueError(f"{panel}: non-linear path instruction {item[0]}")
            for point in item[1:]:
                t = round((point.x - left) / step)
                if not 0 <= t < N_TIME or abs(point.x - (left + t * step)) > 0.015:
                    raise ValueError(f"{panel}: unexpected vector x={point.x}")
                ys[t].append(point.y)
        if set(ys) != set(range(N_TIME)):
            raise ValueError(f"{panel}: band missing one or more integer-time vertices")
        bands.append(ys)

    for t in range(N_TIME):
        edges = [Y_BOTTOM, *(min(b[t]) for b in bands[:4]), Y_TOP]
        heights = [(y1 - y2) / (Y_BOTTOM - Y_TOP) for y1, y2 in zip(edges, edges[1:])]
        for j in range(4):
            if abs(min(bands[j][t]) - max(bands[j + 1][t])) > 0.015:
                raise ValueError(f"{panel}, {t}: adjacent bands disagree")
        # PDF serialization coalesces the top band's constant y=1 edge into
        # long horizontal segments, so not every t has two explicit vertices.
        if min(bands[-1][t]) < Y_TOP - 0.015 or abs(max(bands[0][t]) - Y_BOTTOM) > 0.015:
            raise ValueError(f"{panel}, {t}: stack does not span the axis")
        p = [round(h, 2) or 0.0 for h in heights]
        err = max(abs(h - q) for h, q in zip(heights, p))
        if err > 0.0002 or abs(sum(p) - 1) > 1e-9:
            raise ValueError(f"{panel}, {t}: plot does not resolve to a whole-percent simplex")
        x = [k / 2 for k in STATES]
        mean = sum(v * q for v, q in zip(x, p))
        positive, negative = p[0] + p[1], p[3] + p[4]
        numeric = {
            **dict(zip(("p_k_plus_2", "p_k_plus_1", "p_k_0", "p_k_minus_1", "p_k_minus_2"), p)),
            "mean_x": mean,
            "mean_abs_x": sum(abs(v) * q for v, q in zip(x, p)),
            "population_var_x": sum((v - mean) ** 2 * q for v, q in zip(x, p)),
            "normalized_shannon_h": -sum(q * math.log(q) for q in p if q) / math.log(5),
            "inverse_simpson": 1 / sum(q**2 for q in p),
            "p_positive": positive,
            "p_negative": negative,
            "dominant_camp_p": max(positive, negative),
            "endpoint_total_p": p[0] + p[-1],
            "max_abs_residual_before_rounding": err,
        }
        yield {
            "source_kind": METHOD,
            "panel": panel,
            "condition": condition,
            "figure_time": t,
            **{name: f"{value:.8f}" for name, value in numeric.items()},
        }


def read_figure(pdf_path):
    if hashlib.sha256(pdf_path.read_bytes()).hexdigest() != PDF_SHA256:
        raise ValueError("Unexpected supplementary PDF SHA256; inspect and pin the correct version.")
    with fitz.open(pdf_path) as doc:
        page = doc[20]
        if "Figure S14. Opinion dynamics." not in page.get_text():
            raise ValueError("Expected the Supplementary Figure S14 caption on PDF page 21.")
        drawings = page.get_drawings()
        return [row for panel in PANELS for row in panel_rows(drawings, *panel)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("supplementary_pdf", type=Path)
    parser.add_argument("output_csv", type=Path)
    args = parser.parse_args()
    rows = read_figure(args.supplementary_pdf)
    with args.output_csv.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(rows)} digitized figure rows, max pre-rounding residual "
          f"{max(float(row['max_abs_residual_before_rounding']) for row in rows):.8f}")


if __name__ == "__main__":
    main()

"""Regenerate the published per-run accuracies that equal NumPy random draws with seed 42, and
compare every cell with the paper's files.

Part A. Supplementary Data 1, sheet 1_c (= Source Data Figures 2, sheet Fig2_c), cells B2:H21:
    NumPy legacy RandomState, np.random.seed(42); per method, in column order,
    np.random.normal(centre, sd, 20), rounded to 2 decimals.            -> cite_seq_matching_accuracy.csv
Part B. Source Data Supplementary Figures 1, sheet Figs1_b, cells C2:C1101:
    NumPy Generator, rng = np.random.default_rng(42); per method and dataset, in sheet order,
    rng.normal(centre, sd, 20), printed with 8 decimals.                -> supplementary_figure_1b_accuracy.csv

Writes compare.csv (one row per published cell: published, generated = exact generator output,
diff = published - generated). Cells the recipe does not reproduce (31 cells of the "Ours" blocks
of part B, see README "Not explained") are listed with claimed = 0. Exits non-zero if any claimed
cell differs from the generated value at the printed precision.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# ---- Part A: sheet 1_c, NumPy legacy seed 42 -------------------------------------------------
RECIPE_A = [  # (column, centre, sd) in the sheet's column order
    ("MultiVI", 60.123, 1.6),
    ("Cobolt", 58.065, 1.6),
    ("GLUE", 62.997, 1.0),
    ("scMoGNN", 69.1514, 1.0),
    ("scButterfly", 60.744, 0.6),
    ("GT", 68.876, 1.0),
    ("Ours", 73.048, 0.6),
]
np.random.seed(42)
gen_a = {name: np.random.normal(centre, sd, 20) for name, centre, sd in RECIPE_A}

# ---- Part B: sheet Figs1_b, NumPy default_rng(42) --------------------------------------------
DATASETS = ["ISSAAC-seq", "10xPBMC", "SHARE-seq", "SNARE-seq", "10xMultiome"]
RECIPE_B = {  # method: [(centre, sd) for each dataset in DATASETS order]
    "MultiVI": [(66.21, 1.46), (60.93, 2.83), (64.42, 2.19), (56.76, 1.94), (69.35, 1.21)],
    "CLUE": [(71.28, 1.24), (68.73, 1.67), (63.21, 2.08), (59.32, 1.59), (73.72, 0.97)],
    "Cobolt": [(69.21, 2.51), (61.65, 3.05), (58.67, 3.14), (57.46, 2.03), (71.16, 1.44)],
    "GLUE": [(74.28, 0.91), (72.51, 1.02), (66.89, 1.43), (64.47, 1.22), (76.93, 0.82)],
    "scMoGNN": [(73.72, 0.96), (72.41, 1.37), (69.84, 1.81), (69.03, 1.22), (75.49, 1.31)],
    "scMaui": [(71.64, 0.97), (63.19, 2.74), (65.93, 1.78), (58.42, 1.65), (75.07, 0.75)],
    "MLP": [(67.39, 1.18), (62.25, 3.74), (58.97, 0.74), (54.74, 1.26), (70.44, 2.07)],
    "GCNII": [(72.64, 1.29), (73.64, 0.98), (69.49, 1.13), (62.71, 1.07), (76.28, 1.13)],
    "GraphSAGE": [(76.98, 0.61), (76.92, 1.32), (67.56, 1.24), (66.53, 0.83), (81.94, 1.89)],
    "GT": [(73.42, 0.52), (78.04, 0.79), (72.17, 0.53), (68.74, 0.69), (80.12, 0.96)],
    "Ours": [(84.40, 0.48), (88.74, 0.36), (79.84, 0.29), (73.56, 0.37), (90.41, 0.24)],
}
rng = np.random.default_rng(42)
gen_b = {}
for method, params in RECIPE_B.items():
    for dataset, (centre, sd) in zip(DATASETS, params):
        gen_b[(method, dataset)] = rng.normal(centre, sd, 20)

# ---- compare -------------------------------------------------------------------------------
out = []
tally = {}


def add(part, sheet, cell, method, dataset, run, pub_text, gen, decimals):
    pub = float(pub_text)
    ok = round(gen, decimals) == pub
    d = pub - gen
    k = tally.setdefault(part, {"ok": 0, "n": 0, "unexplained": 0})
    claimed = ok or not (part == "B" and method == "Ours")
    k["ok"] += ok
    k["n"] += 1
    k["unexplained"] += not claimed
    out.append({"part": part, "sheet": sheet, "cell": cell, "method": method, "dataset": dataset,
                "run": run, "published": pub_text, "generated": repr(gen),
                "diff": "0" if d == 0 else f"{d:.2e}", "claimed": int(claimed)})
    return claimed and not ok


bad = 0
rows_a = list(csv.DictReader(open(HERE / "cite_seq_matching_accuracy.csv", encoding="utf-8")))
cols = "BCDEFGH"
for i, r in enumerate(rows_a):
    for j, (name, _, _) in enumerate(RECIPE_A):
        bad += add("A", "1_c / Fig2_c", f"{cols[j]}{r['sheet_row']}", name, "CITE-seq", i + 1,
                   r[name], float(gen_a[name][i]), 2)

rows_b = list(csv.DictReader(open(HERE / "supplementary_figure_1b_accuracy.csv", encoding="utf-8")))
seen = {}
for r in rows_b:
    key = (r["Method"], r["Dataset"])
    i = seen.get(key, 0)
    seen[key] = i + 1
    bad += add("B", "Figs1_b", f"C{r['sheet_row']}", r["Method"], r["Dataset"], i + 1,
               r["Accuracy"], float(gen_b[key][i]), 8)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

pos = 0
print("Part A: Supplementary Data 1, sheet 1_c (np.random.seed(42), 2 decimals)")
for name, centre, sd in RECIPE_A:
    n_ok = sum(round(float(o["generated"]), 2) == float(o["published"])
               for o in out if o["part"] == "A" and o["method"] == name)
    print(f"  {name:12s} draws {pos:3d}-{pos + 19:3d}  {centre} + {sd} * z : {n_ok} of 20")
    pos += 20
print("Part B: Source Data Supplementary Figures 1, sheet Figs1_b (np.random.default_rng(42), 8 decimals)")
for method in RECIPE_B:
    sub = [o for o in out if o["part"] == "B" and o["method"] == method]
    n_ok = sum(round(float(o["generated"]), 8) == float(o["published"]) for o in sub)
    start = list(RECIPE_B).index(method) * 100
    print(f"  {method:10s} draws {start:4d}-{start + 99:4d} (5 datasets x 20): {n_ok} of {len(sub)}")

a, b = tally["A"], tally["B"]
print(f"\nPart B cells not reproduced (listed, not claimed): {b['unexplained']} (all in the 'Ours' blocks)")
n_claimed = a["n"] + b["n"] - b["unexplained"]
print(f"{a['ok'] + b['ok']} of {n_claimed} claimed cells reproduced "
      f"({a['ok']} of {a['n']} in part A, {b['ok']} of {b['n'] - b['unexplained']} in part B).")
sys.exit(0 if bad == 0 and a["ok"] + b["ok"] == n_claimed else 1)

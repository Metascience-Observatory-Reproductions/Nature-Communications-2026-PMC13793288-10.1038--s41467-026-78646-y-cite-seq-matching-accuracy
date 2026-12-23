"""Consistency checks on Supplementary Data 1c and Source Data sheet Figs1_b that need no generator.

Reads cite_seq_matching_accuracy.csv (the 20 x 7 per-run values), supplementary_data_1c_summary.csv
(the sheet's own Mean, Std and P-value rows) and figure_comparison.csv (written by
make_overlays.py). Two checks also read the authors' Source Data workbooks if they are present
under sources/ (not part of this repository; see README) and are skipped otherwise.
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "cite_seq_matching_accuracy.csv", encoding="utf-8")))
METHODS = ["MultiVI", "Cobolt", "GLUE", "scMoGNN", "scButterfly", "GT", "Ours"]
X = {m: np.array([float(r[m]) for r in rows]) for m in METHODS}
summ = {r["statistic"]: r for r in csv.DictReader(open(HERE / "supplementary_data_1c_summary.csv", encoding="utf-8"))}

print("1. The sheet's Mean and Std rows are the mean and sample SD (ddof=1) of all 20 rows per method:")
n_ok = 0
for m in METHODS:
    mean, sd = X[m].mean(), X[m].std(ddof=1)
    ok = round(mean, 2) == float(summ["Mean"][m]) and round(sd, 2) == float(summ["Std"][m])
    n_ok += ok
    print(f"   {m:12s} n={len(X[m])}  mean {mean:.4f} (published {summ['Mean'][m]})  "
          f"SD {sd:.4f} (published {summ['Std'][m]})  first 10 rows only: {X[m][:10].mean():.2f} / {X[m][:10].std(ddof=1):.2f}")
print(f"   {n_ok} of {len(METHODS)} columns: Mean and Std reproduced from 20 values per method.\n")

print("2. The sheet's P-value row (Ours vs each method) is a two-sided Welch t test on the 20 values per")
print("   method; with n = 10, as the Methods state, the same means and SDs give other P values:")
n_ok = 0
for m in METHODS[:-1]:
    p20 = stats.ttest_ind(X["Ours"], X[m], equal_var=False).pvalue
    p10 = stats.ttest_ind_from_stats(float(summ["Mean"]["Ours"]), float(summ["Std"]["Ours"]), 10,
                                     float(summ["Mean"][m]), float(summ["Std"][m]), 10, equal_var=False).pvalue
    ok = f"{p20:.2e}" == f"{float(summ['P-value'][m]):.2e}"
    n_ok += ok
    print(f"   {m:12s} published {float(summ['P-value'][m]):.2e}   Welch on 20 values {p20:.2e}   "
          f"Welch from mean/SD with n=10 {p10:.2e}")
print(f"   {n_ok} of {len(METHODS) - 1} P values equal the Welch test on 20 values to 3 significant digits.\n")

print("3. For comparison, Supplementary Data 1a (ISSAAC-seq accuracy, sheet 1_a) gives Ours 84.40 +/- 0.41,")
print("   best GNN (GraphSAGE) 76.98 +/- 0.53 and best VAE (GLUE) 74.28 +/- 1.26; its printed P values")
print("   3.08e-17 and 8.37e-11 are Welch tests from these means and SDs with n = 10:")
for name, mb, sb, pub in [("GraphSAGE", 76.98, 0.53, "3.08e-17"), ("GLUE", 74.28, 1.26, "8.37e-11")]:
    p10 = stats.ttest_ind_from_stats(84.40, 0.41, 10, mb, sb, 10, equal_var=False).pvalue
    p20 = stats.ttest_ind_from_stats(84.40, 0.41, 20, mb, sb, 20, equal_var=False).pvalue
    print(f"   Ours vs {name:9s}: n=10 -> {p10:.2e}, n=20 -> {p20:.2e}; published {pub}")
print()

diff = float(summ["Mean"]["Ours"]) - max(float(summ["Mean"][m]) for m in METHODS[:-1])
print(f"4. Results text: 'outperforming the best baseline by 3.8% (Fig. 2c)'. Sheet means: Ours "
      f"{summ['Mean']['Ours']} minus best baseline scMoGNN {summ['Mean']['scMoGNN']} = {diff:.2f} points.\n")

print("5. Every published cell has at most 2 decimals; centres and SDs that reproduce all 20 cells of a")
print("   column (linear programme over value = a + b * z, z = NumPy seed-42 normal draws, printed = round(., 2)):")
z = np.random.RandomState(42).standard_normal(140)
for k, m in enumerate(METHODS):
    zz = z[20 * k:20 * k + 20]
    p = X[m]
    assert all(abs(v * 100 - round(v * 100)) < 1e-6 for v in p)
    A = np.r_[np.c_[np.ones(20), zz], -np.c_[np.ones(20), zz]]
    bnd = np.r_[p + 0.005, -(p - 0.005)]
    ext = [linprog(c, A_ub=A, b_ub=bnd, bounds=[(None, None)] * 2).x for c in [(1, 0), (-1, 0), (0, 1), (0, -1)]]
    print(f"   {m:12s} draws {20 * k:3d}-{20 * k + 19:3d}: centre {ext[0][0]:.4f} to {ext[1][0]:.4f}, "
          f"SD {ext[2][1]:.4f} to {ext[3][1]:.4f}")
print("   Read as floor() instead of round(), every centre range shifts up by 0.005; the draws are the same.\n")

print("6. Fig. 2c box plot compared with the file (figure_comparison.csv, from make_overlays.py; boxes read")
print("   off the published raster at about 0.074 points per pixel):")
fc_all = list(csv.DictReader(open(HERE / "figure_comparison.csv", encoding="utf-8")))
fc = [r for r in fc_all if r["panel"] == "Fig. 2c"]
d = np.array([abs(float(r["difference"])) for r in fc])
print(f"   {int((d <= 0.1).sum())} of {len(fc)} box statistics (7 boxes x whisker ends, quartiles, median) equal the "
      f"values recomputed from the 20 file values per method within 0.1 point; largest difference {d.max():.2f}.")
for m in ("MultiVI", "scMoGNN"):
    pub_q1 = [r for r in fc if r["group"] == m and r["statistic"] == "q1"][0]["published_read"]
    print(f"   {m} lower quartile: published {pub_q1}, exclusive (weibull) {np.percentile(X[m], 25, method='weibull'):.2f}, "
          f"default linear {np.percentile(X[m], 25):.2f}")
gt = X["GT"]
print(f"   GT values above the upper whisker, not drawn as points in the figure: {sorted(gt[gt > 70.03].tolist())}\n")

src = HERE / "sources" / "srcdata" / "Source Data"
try:
    import openpyxl
    wb = openpyxl.load_workbook(src / "Source Data Figures 2.xlsx", data_only=True)
    ws = wb["Fig2_c"]
    same = sum(ws.cell(2 + i, 2 + j).value == float(rows[i][m]) for i in range(20) for j, m in enumerate(METHODS))
    print(f"7. Source Data Figures 2.xlsx, sheet Fig2_c: {same} of 140 cells equal Supplementary Data 1, sheet 1_c.")
    ws = wb["Fig2_a"]
    ok = tot = 0
    sd1 = openpyxl.load_workbook(HERE / "sources" / "41467_2026_78646_MOESM2_ESM.xlsx")["1_a"]
    for r in ws.iter_rows(min_row=2, min_col=14, max_col=25, values_only=True):
        if r[0] in (None, "Method"):
            continue
        runs = np.array(r[2:12], float)
        ds = ["ISSAAC-seq", "10×PBMC", "SHARE-seq", "SNARE-seq", "10×Multiome"].index(r[1])
        for rr in range(4, 15):
            if sd1.cell(rr, 1).value == r[0]:
                tot += 1
                ok += (round(runs.mean(), 2) == sd1.cell(rr, 2 + 2 * ds).value
                       and round(runs.std(ddof=1), 2) == sd1.cell(rr, 3 + 2 * ds).value)
    if tot:
        print(f"   Sheet Fig2_a (Fig. 2a, ATAC-RNA matching) lists 10 runs per method and dataset: {ok} of {tot} "
              f"method-dataset means and SDs in Supplementary Data 1a are reproduced from those 10 runs.")
except (FileNotFoundError, ImportError) as e:
    print(f"7. Skipped (Source Data workbook not present: {type(e).__name__}).")

# ---- Supplementary Fig. 1b (Source Data Supplementary Figures 1, sheet Figs1_b) -------------
rows_b = list(csv.DictReader(open(HERE / "supplementary_figure_1b_accuracy.csv", encoding="utf-8")))
groups = {}
for r in rows_b:
    groups.setdefault((r["Method"], r["Dataset"]), []).append(float(r["Accuracy"]))
print(f"\n8. Sheet Figs1_b holds {len(rows_b)} values: {len(groups)} method-dataset groups x "
      f"{sorted(set(len(v) for v in groups.values()))} values; Supplementary Fig. 1 legend: '20 independent runs'.")
# Supplementary Data 1a (sheet 1_a) means and SDs, transcribed in supplementary_data_1a_accuracy.csv
sd1a = {(r["Method"], r["Dataset"]): (float(r["Mean"]), float(r["Std"]))
        for r in csv.DictReader(open(HERE / "supplementary_data_1a_accuracy.csv", encoding="utf-8"))}
cmp_rows = [o for o in csv.DictReader(open(HERE / "compare.csv", encoding="utf-8")) if o["part"] == "B"]
import re  # noqa: E402
src = open(HERE / "replay.py", encoding="utf-8").read()
centres = {}
for m, body in re.findall(r'"(\w+)": \[(\(.*?\))\],', src):
    for ds, (c, sd) in zip(["ISSAAC-seq", "10xPBMC", "SHARE-seq", "SNARE-seq", "10xMultiome"],
                           re.findall(r"\(([\d.]+), ([\d.]+)\)", body)):
        centres[(m, ds)] = (float(c), float(sd))
same_mean = sum(abs(centres[k][0] - sd1a[k][0]) < 1e-9 for k in centres)
same_sd = sum(abs(centres[k][1] - sd1a[k][1]) < 1e-9 for k in centres)
print(f"9. The centre used for each Figs1_b group equals the Supplementary Data 1a mean for {same_mean} of "
      f"{len(centres)} groups; the spread equals the 1a SD for {same_sd} of {len(centres)} "
      f"(e.g. MultiVI ISSAAC-seq: spread {centres[('MultiVI', 'ISSAAC-seq')][1]}, 1a SD {sd1a[('MultiVI', 'ISSAAC-seq')][1]}).")
n_eq_mean = sum(round(np.mean(v), 2) == sd1a[k][0] for k, v in groups.items())
print(f"   Sample means of the 20 file values equal the 1a means (2 decimals) for {n_eq_mean} of {len(groups)} groups.")
print("10. 'Ours' blocks (draws 1000-1099): published minus generated, by dataset:")
for ds in ["ISSAAC-seq", "10xPBMC", "SHARE-seq", "SNARE-seq", "10xMultiome"]:
    d = [round(float(o["published"]) - float(o["generated"]), 6) for o in cmp_rows
         if o["method"] == "Ours" and o["dataset"] == ds]
    nz = [x for x in d if x != 0]
    print(f"   {ds:12s} {20 - len(nz)} of 20 equal; others differ by {sorted(nz)}")
fs1 = [r for r in fc_all if r["panel"].startswith("Supp. Fig. 1b")]
d1 = np.array([abs(float(r["difference"])) for r in fs1])
print(f"11. Supplementary Fig. 1b (figure_comparison.csv): {int((d1 <= 0.1).sum())} of {len(fs1)} recomputed quartiles and "
      f"medians (linear quartiles, 55 boxes) lie within 0.1 point of a published box line; largest {d1.max():.2f}.")

# ---- the 31 'Ours' cells of Figs1_b that differ from the draws -------------------------------
ours = [o for o in cmp_rows if o["method"] == "Ours" and o["claimed"] == "0"]
d = np.array([float(o["published"]) - float(o["generated"]) for o in ours])
whole = int(np.sum(np.abs(d - np.round(d)) < 1e-6))
tenths = int(np.sum(np.abs(d * 10 - np.round(d * 10)) < 1e-5))
print(f"12. The {len(ours)} 'Ours' cells of Figs1_b that differ from their draws differ by a whole number in {whole} "
      f"(+1 or -1: {int(np.sum(np.abs(np.abs(d) - 1) < 1e-6))}; +2 or -2: {int(np.sum(np.abs(np.abs(d) - 2) < 1e-6))}) "
      f"and by a multiple of 0.1 in {tenths} of {len(ours)}; "
      f"{int(np.sum(d > 0))} are higher and {int(np.sum(d < 0))} lower than the draw.")
ours_all = {}
for o in cmp_rows:
    if o["method"] == "Ours":
        ours_all.setdefault(o["dataset"], []).append((float(o["published"]), float(o["generated"])))
for ds, v in ours_all.items():
    p, g = np.array(v).T
    print(f"    {ds:12s} file mean {p.mean():.2f} SD {p.std(ddof=1):.2f}; draws mean {g.mean():.2f} SD {g.std(ddof=1):.2f}; "
          f"1a: {sd1a[('Ours', ds)][0]:.2f} +/- {sd1a[('Ours', ds)][1]:.2f}; changes sum to {np.sum(p - g):+.6f}")

# ---- blocks by seed (README table) ----------------------------------------------------------
cmp_all = list(csv.DictReader(open(HERE / "compare.csv", encoding="utf-8")))
print("\n13. Blocks by seed (README table):")
print("| seed | generator | blocks | cells reproduced | draws used | where |")
print("|---|---|---|---|---|---|")
tot_b = tot_c = 0
for part, gen, nblocks, draws, where in [
        ("A", "NumPy legacy `np.random.seed`, `normal`", 7, "0-139",
         "Supplementary Data 1 sheet `1_c` (= Source Data `Fig2_c`), B2:H21, one block per column"),
        ("B", "NumPy `default_rng`, `Generator.normal`", 55, "0-1099",
         "Source Data Supplementary Figures 1, sheet `Figs1_b`, C2:C1101, one block of 20 rows per method and dataset")]:
    n = sum(o["claimed"] == "1" for o in cmp_all if o["part"] == part)
    tot_b += nblocks
    tot_c += n
    print(f"| 42 | {gen} | {nblocks} | {n} | {draws} | {where} |")
print(f"| total | | {tot_b} | {tot_c} | | |")

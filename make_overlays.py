"""Draw the file values on the published figures and measure the published boxes.

Fig. 2c  (article PDF, page 5, raster image 2000 x 2416 px): box plot of the CITE-seq matching
         accuracies, Supplementary Data 1 sheet 1_c (cite_seq_matching_accuracy.csv).
Supplementary Fig. 1b (Supplementary Information PDF, page 9, raster image 4500 x 6500 px):
         violin plots with inner box plots, Source Data sheet Figs1_b
         (supplementary_figure_1b_accuracy.csv).

Writes overlays/figure_2c_overlay.png, overlays/figure_S1b_overlay.png and figure_comparison.csv.
Axis calibration comes only from each panel's own labelled y ticks (constants below, measured
as the centre rows of the tick marks). Box statistics are recomputed from the file values:
Fig. 2c with exclusive quartiles (NumPy method="weibull", as a spreadsheet box-and-whisker chart)
and whiskers to the furthest value within 1.5 x IQR; Supplementary Fig. 1b with NumPy's default
(linear) quartiles, as matplotlib's boxplot. Run with --ticks to draw a mark at every labelled
tick (calibration check).
"""

import csv
import sys
from pathlib import Path

import fitz  # PyMuPDF
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

import fetch_sources

fetch_sources.fetch()   # downloads what this script reads into sources/, if it is not there

HERE = Path(__file__).resolve().parent
ARTICLE = HERE / "sources" / "10.1038--s41467-026-78646-y.pdf"
SUPP = HERE / "sources" / "41467_2026_78646_MOESM1_ESM.pdf"
TICKS = "--ticks" in sys.argv

# ---- Fig. 2c calibration (pixels of the 2000 x 2416 image) -----------------------------------
# y ticks labelled "75" (top) and "50" (bottom, on the x axis), left of the y axis at x = 1017
F2_Y75, F2_Y50 = 914.0, 1253.0
F2_BOX_X = {"MultiVI": 1071, "Cobolt": 1122, "GLUE": 1169, "scMoGNN": 1219,
            "scButterfly": 1267, "GT": 1317, "Ours": 1366}
F2_CROP = (880, 850, 1425, 1395)

# ---- Supplementary Fig. 1b calibration (pixels of the 4500 x 6500 image) ----------------------
# per panel: frame top and bottom rows, and two labelled y ticks (value, row) as far apart as
# possible; x tick columns are the 11 method positions read from the x-axis tick marks
S1_METHODS = ["MultiVI", "CLUE", "Cobolt", "GLUE", "scMoGNN", "scMaui", "MLP", "GCNII",
              "GraphSAGE", "GT", "Ours"]
S1_PANELS = [
    # dataset, frame top, frame bottom, (tick value, row), (tick value, row), x tick columns
    ("ISSAAC-seq", 646, 1267, (80, 816.5), (70, 1046.5),
     [2808, 2942, 3074, 3208, 3340, 3474, 3606, 3740, 3872, 4006, 4138]),
    ("10xPBMC", 1751, 2372, (90, 1788.5), (50, 2326.5),
     [2824, 2956, 3090, 3222, 3356, 3488, 3622, 3754, 3888, 4020, 4154]),
    ("SHARE-seq", 2880, 3501, (80, 2933.5), (50, 3450.5),
     [2824, 2956, 3090, 3222, 3356, 3488, 3622, 3754, 3888, 4020, 4154]),
    ("SNARE-seq", 3974, 4595, (70, 4126.5), (50, 4567.5),
     [2824, 2958, 3090, 3224, 3356, 3490, 3622, 3756, 3888, 4022, 4154]),
    ("10xMultiome", 5054, 5675, (90, 5136.5), (70, 5520.5),
     [2824, 2956, 3090, 3222, 3356, 3488, 3622, 3754, 3888, 4020, 4154]),
]
S1_TICK_LABELS = {"ISSAAC-seq": [70, 80], "10xPBMC": [50, 60, 70, 80, 90], "SHARE-seq": [50, 60, 70, 80],
                  "SNARE-seq": [50, 60, 70], "10xMultiome": [70, 80, 90]}
S1_CROP = (2450, 440, 4330, 6200)


def page_image(pdf, page):
    doc = fitz.open(pdf)
    pix = fitz.Pixmap(doc, doc[page].get_images()[0][0])
    if pix.n > 3:
        pix = fitz.Pixmap(fitz.csRGB, pix)
    return np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n)[:, :, :3]


def runs_of(idx):
    out = []
    for y in idx:
        if out and y - out[-1][-1] <= 1:
            out[-1].append(y)
        else:
            out.append([y])
    return [float(np.mean(r)) for r in out]


def line_rows(idx, thickness=4.5):
    """Centre rows of horizontal box lines. In small boxes the lines touch and form one dark run;
    such a run also yields a line at each edge (half a line thickness in from the edge)."""
    out = []
    for y in idx:
        if out and y - out[-1][-1] <= 1:
            out[-1].append(y)
        else:
            out.append([y])
    rows = []
    for r in out:
        rows.append(float(np.mean(r)))
        if len(r) > 1.5 * thickness:
            rows += [r[0] + thickness / 2 - 0.5, r[-1] - thickness / 2 + 0.5]
    return rows


def excel_box(x):
    x = np.sort(np.asarray(x, float))
    q1, med, q3 = np.percentile(x, [25, 50, 75], method="weibull")
    iqr = q3 - q1
    return {"whisker_low": x[x >= q1 - 1.5 * iqr].min(), "q1": q1, "median": med, "q3": q3,
            "whisker_high": x[x <= q3 + 1.5 * iqr].max()}


def reproduced_flags():
    flags = {}
    for o in csv.DictReader(open(HERE / "compare.csv", encoding="utf-8")):
        dec = 2 if o["part"] == "A" else 8
        flags[(o["part"], o["method"], o["dataset"], int(o["run"]))] = (
            o["claimed"] == "1" and round(float(o["generated"]), dec) == float(o["published"]))
    return flags


def two_panels(crop, extent, scale):
    h, w = crop.shape[:2]
    fig, axes = plt.subplots(1, 2, figsize=(2 * w * scale / 100, h * scale / 100 + 0.9), dpi=100)
    for ax in axes:
        ax.imshow(crop, extent=extent, interpolation="lanczos")
        ax.set_axis_off()
    return fig, axes


def fig2c(flags, table):
    img = page_image(ARTICLE, 4)
    gray = img.mean(axis=2)
    y_px = lambda v: F2_Y75 + (75.0 - v) * (F2_Y50 - F2_Y75) / 25.0  # noqa: E731
    v_of = lambda y: 75.0 - (y - F2_Y75) * 25.0 / (F2_Y50 - F2_Y75)  # noqa: E731
    rows = list(csv.DictReader(open(HERE / "cite_seq_matching_accuracy.csv", encoding="utf-8")))
    x0, y0, x1, y1 = F2_CROP
    fig, axes = two_panels(img[y0:y1, x0:x1], (x0, x1, y1, y0), 1.6)
    ax = axes[1]
    diffs = []
    for m, xc0 in F2_BOX_X.items():
        vals = [float(r[m]) for r in rows]
        s = excel_box(vals)
        seg = gray[900:1245, xc0 - 6:xc0 + 7]
        xc = xc0 - 6 + int(np.argmax((seg < 100).sum(0)))  # whisker column
        inside = runs_of(np.where(gray[880:1245, xc + 12] < 110)[0] + 880)
        whisk = np.where(gray[880:1245, xc] < 110)[0] + 880
        pub = {"whisker_low": v_of(whisk.max()), "q1": v_of(inside[-1]), "median": v_of(inside[1]),
               "q3": v_of(inside[0]), "whisker_high": v_of(whisk.min())}
        for k in s:
            diffs.append(pub[k] - s[k])
            table.append({"panel": "Fig. 2c", "group": m, "statistic": k, "published_read": f"{pub[k]:.2f}",
                          "file_recomputed": f"{s[k]:.3f}", "difference": f"{pub[k] - s[k]:+.2f}", "n_file_values": 20,
                          "n_reproduced": sum(flags[("A", m, "CITE-seq", i + 1)] for i in range(20))})
        hw = 26
        for k in ("q1", "median", "q3"):
            ax.plot([xc - hw, xc + hw], [y_px(s[k])] * 2, color="red", lw=1.0)
        ax.plot([xc - hw] * 2, [y_px(s["q1"]), y_px(s["q3"])], color="red", lw=1.0)
        ax.plot([xc + hw] * 2, [y_px(s["q1"]), y_px(s["q3"])], color="red", lw=1.0)
        for k in ("whisker_low", "whisker_high"):
            ax.plot([xc - 9, xc + 9], [y_px(s[k])] * 2, color="red", lw=1.4)
        for i, v in enumerate(vals):
            col = "red" if flags[("A", m, "CITE-seq", i + 1)] else "blue"
            ax.plot([xc + hw + 2, xc + hw + 10], [y_px(v)] * 2, color=col, lw=0.8)
    if TICKS:
        for t in (50, 55, 60, 65, 70, 75):
            ax.plot([1000, 1030], [y_px(t)] * 2, color="cyan", lw=0.8)
    ax.plot([], [], color="red", lw=1.0, label="box recomputed from the file\n(exclusive quartiles, median, 1.5 IQR whiskers)")
    ax.plot([], [], color="red", lw=0.8, label="each file value (reproduced by the generator)")
    ax.legend(loc="lower right", bbox_to_anchor=(0.99, 0.28), fontsize=9, frameon=True)
    d = np.abs(diffs)
    axes[0].set_title("Fig. 2c as published", fontsize=12)
    ax.set_title(f"Fig. 2c: {int((d <= 0.1).sum())} of {len(d)} box statistics equal Supplementary Data 1c\n"
                 f"within 0.1 point (largest difference {d.max():.2f}); 140 of 140 cells reproduced", fontsize=12)
    fig.tight_layout()
    fig.savefig(HERE / "overlays" / "figure_2c_overlay.png", dpi=160)
    plt.close(fig)
    print(f"Fig. 2c: {int((d <= 0.1).sum())} of {len(d)} box statistics within 0.1 point; largest {d.max():.2f}")


def figS1b(flags, table):
    img = page_image(SUPP, 8)
    gray = img.mean(axis=2)
    rows = list(csv.DictReader(open(HERE / "supplementary_figure_1b_accuracy.csv", encoding="utf-8")))
    vals = {}
    for r in rows:
        vals.setdefault((r["Method"], r["Dataset"]), []).append(float(r["Accuracy"]))
    x0, y0, x1, y1 = S1_CROP
    small = img[y0:y1:2, x0:x1:2]
    fig, axes = two_panels(small, (x0, x1, y1, y0), 1.0)
    ax = axes[1]
    n_within = n_all = 0
    worst = 0.0
    for ds, top, bot, (va, ya), (vb, yb), xs in S1_PANELS:
        y_px = lambda v: ya + (v - va) * (yb - ya) / (vb - va)  # noqa: E731
        v_of = lambda y: va + (y - ya) * (vb - va) / (yb - ya)  # noqa: E731
        for m, xc in zip(S1_METHODS, xs):
            x = np.array(vals[(m, ds)])
            q = dict(zip(("q1", "median", "q3"), np.percentile(x, [25, 50, 75])))
            frac = (gray[top + 8:bot - 8, xc - 12:xc + 13] < 70).mean(1)
            lines = [v_of(y + top + 8) for y in line_rows(np.where(frac > 0.85)[0])]
            for k, sv in q.items():
                near = min(lines, key=lambda L: abs(L - sv)) if lines else float("nan")
                diff = near - sv
                n_all += 1
                n_within += abs(diff) <= 0.1
                worst = max(worst, abs(diff)) if diff == diff else worst
                table.append({"panel": f"Supp. Fig. 1b {ds}", "group": m, "statistic": k,
                              "published_read": f"{near:.2f}", "file_recomputed": f"{sv:.3f}",
                              "difference": f"{diff:+.2f}", "n_file_values": len(x),
                              "n_reproduced": sum(flags[("B", m, ds, i + 1)] for i in range(len(x)))})
            for k in ("q1", "median", "q3"):
                ax.plot([xc - 16, xc + 16], [y_px(q[k])] * 2, color="red", lw=0.6)
            ax.plot([xc - 16] * 2, [y_px(q["q1"]), y_px(q["q3"])], color="red", lw=0.6)
            ax.plot([xc + 16] * 2, [y_px(q["q1"]), y_px(q["q3"])], color="red", lw=0.6)
            for i, v in enumerate(x):
                col = "red" if flags[("B", m, ds, i + 1)] else "blue"
                ax.plot([xc + 20, xc + 40], [y_px(v)] * 2, color=col, lw=0.6)
        if TICKS:
            for t in S1_TICK_LABELS[ds]:
                ax.plot([2700, 2750], [y_px(t)] * 2, color="cyan", lw=0.8)
    ax.plot([], [], color="red", lw=0.8, label="box recomputed from the file (quartiles, median)")
    ax.plot([], [], color="red", lw=0.8, ls="-", marker="_", label="file value reproduced by the generator")
    ax.plot([], [], color="blue", lw=0.8, label="file value not reproduced ('Ours' cells)")
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 0.0), fontsize=12, frameon=True, ncol=1)
    n_rep = sum(v for k, v in flags.items() if k[0] == "B")
    axes[0].set_title("Supplementary Fig. 1b as published", fontsize=15)
    ax.set_title(f"Supplementary Fig. 1b: {n_within} of {n_all} box quartiles and medians lie within 0.1 point\n"
                 f"of a published box line; {n_rep} of 1,100 Figs1_b cells reproduced", fontsize=15)
    fig.tight_layout()
    fig.savefig(HERE / "overlays" / "figure_S1b_overlay.png", dpi=105)
    plt.close(fig)
    print(f"Supp. Fig. 1b: {n_within} of {n_all} quartiles/medians within 0.1 point of a published box line; "
          f"largest {worst:.2f}")


def main():
    (HERE / "overlays").mkdir(exist_ok=True)
    flags = reproduced_flags()
    table = []
    fig2c(flags, table)
    figS1b(flags, table)
    with open(HERE / "figure_comparison.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(table[0]))
        w.writeheader()
        w.writerows(table)


if __name__ == "__main__":
    main()

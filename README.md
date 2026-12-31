# Reproducing data in "Recommendation system-inspired learning of crossmodal interaction patterns between chromatin accessibility and gene expression" with a random number generator

**Summary**

- All 140 per-run accuracy values for the CITE-seq (RNA-protein) matching benchmark, in Supplementary Data 1, sheet `1_c` (20 rows × 7 methods), equal NumPy's legacy generator seeded with 42: `np.random.normal(centre, sd, 20)` once per method, in the sheet's column order (draws 0-139 of one stream), rounded to 2 decimals. The same 140 values are the Source Data sheet `Fig2_c`, and the published Fig. 2c box plot is drawn from them.
- 1,069 of the 1,100 per-run accuracy values in the Source Data sheet `Figs1_b` (Supplementary Fig. 1b, 11 methods × 5 ATAC-RNA datasets × 20 runs) equal NumPy's `Generator` seeded with 42: `rng.normal(centre, spread, 20)` once per method and dataset, in sheet order (draws 0-1099 of one stream), at all 8 printed decimals. Each centre is the Supplementary Data 1a mean for that method and dataset. The 31 other cells, all in the "Ours" rows, equal their draws plus or minus a whole number in 29 cases.
- The paper presents both sets as benchmark results from repeated runs: "including (n = 10) repeated runs using different random seeds" (Fig. 2 legend) and "Violin plots summarizing matching accuracy across 20 independent runs" (Supplementary Fig. 1 legend). No passage says they were simulated.
- Sheet `1_c`'s Mean, Std and P-value rows are computed from all 20 values per method (Welch t tests with 20 runs per method), while the paper states n = 10 runs.

## Paper

Xiaotang Wang, Xuanwei Lin, Qiaoyi Zhang, Xiaochen Bo, Hao Li, Yongqi Zhang. "Recommendation system-inspired learning of crossmodal interaction patterns between chromatin accessibility and gene expression". *Nature Communications* 17, 11932 (2026). DOI: [10.1038/s41467-026-78646-y](https://doi.org/10.1038/s41467-026-78646-y). Europe PMC: [PMC13793288](https://europepmc.org/article/PMC/PMC13793288).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article ([doi.org/10.1038/s41467-026-78646-y](https://doi.org/10.1038/s41467-026-78646-y)), section "Supplementary information".
   - *Supplementary Data 1* (`41467_2026_78646_MOESM2_ESM.xlsx`; also at <https://pmc-oa-opendata.s3.amazonaws.com/PMC13793288.1/41467_2026_78646_MOESM2_ESM.xlsx>), sheet `1_c`, block "CITE-seq (Acc)": cells B2:H21 hold 140 values (columns MultiVI, Cobolt, GLUE, scMoGNN, scButterfly, GT, Ours; one row per run), and rows 22-24 hold Mean, Std and P-value. `cite_seq_matching_accuracy.csv` in this repository is a transcription of B2:H21 (with the sheet row number), and `supplementary_data_1c_summary.csv` of rows 22-24.
   - *Source Data* (`41467_2026_78646_MOESM8_ESM.zip`; also at <https://pmc-oa-opendata.s3.amazonaws.com/PMC13793288.1/41467_2026_78646_MOESM8_ESM.zip>), file `Source Data Supplementary Figures 1.xlsx`, sheet `Figs1_b`: columns Method, Dataset and Accuracy, cells C2:C1101 hold 1,100 values. `supplementary_figure_1b_accuracy.csv` is a transcription of A2:C1101 (with the sheet row number). The same zip's `Source Data Figures 2.xlsx`, sheet `Fig2_c`, cells B2:H21, repeats the 140 values of sheet `1_c`.
   - `supplementary_data_1a_accuracy.csv` transcribes the accuracy means and SDs of Supplementary Data 1, sheet `1_a`.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Nature-Communications-2026-PMC13793288-10.1038--s41467-026-78646-y-cite-seq-matching-accuracy.git
   cd Nature-Communications-2026-PMC13793288-10.1038--s41467-026-78646-y-cite-seq-matching-accuracy
   ```
3. **Install.** Python 3, then
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (`np.random.seed`), whose stream has not changed between NumPy versions, and NumPy's `Generator` (`np.random.default_rng`, PCG64 bit generator).
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Part A: Supplementary Data 1, sheet 1_c (np.random.seed(42), 2 decimals)
     MultiVI      draws   0- 19  60.123 + 1.6 * z : 20 of 20
     Cobolt       draws  20- 39  58.065 + 1.6 * z : 20 of 20
     GLUE         draws  40- 59  62.997 + 1.0 * z : 20 of 20
     scMoGNN      draws  60- 79  69.1514 + 1.0 * z : 20 of 20
     scButterfly  draws  80- 99  60.744 + 0.6 * z : 20 of 20
     GT           draws 100-119  68.876 + 1.0 * z : 20 of 20
     Ours         draws 120-139  73.048 + 0.6 * z : 20 of 20
   Part B: Source Data Supplementary Figures 1, sheet Figs1_b (np.random.default_rng(42), 8 decimals)
     MultiVI    draws    0-  99 (5 datasets x 20): 100 of 100
     CLUE       draws  100- 199 (5 datasets x 20): 100 of 100
     Cobolt     draws  200- 299 (5 datasets x 20): 100 of 100
     GLUE       draws  300- 399 (5 datasets x 20): 100 of 100
     scMoGNN    draws  400- 499 (5 datasets x 20): 100 of 100
     scMaui     draws  500- 599 (5 datasets x 20): 100 of 100
     MLP        draws  600- 699 (5 datasets x 20): 100 of 100
     GCNII      draws  700- 799 (5 datasets x 20): 100 of 100
     GraphSAGE  draws  800- 899 (5 datasets x 20): 100 of 100
     GT         draws  900- 999 (5 datasets x 20): 100 of 100
     Ours       draws 1000-1099 (5 datasets x 20): 69 of 100

   Part B cells not reproduced (listed, not claimed): 31 (all in the 'Ours' blocks)
   1209 of 1209 claimed cells reproduced (140 of 140 in part A, 1069 of 1069 in part B).
   ```
   Success is the last line `1209 of 1209 ...` and exit status 0. It writes `compare.csv` with the published value, the exact generated value and their difference for every cell, including the 31 cells that are listed but not claimed.
5. **Check it by hand, without this repository's code.** In any Python session with NumPy:
   ```python
   import numpy as np
   np.random.seed(42)
   multivi = np.random.normal(60.123, 1.6, 20)
   print(np.round(multivi[:4], 2))
   rng = np.random.default_rng(42)
   multivi_issaac = rng.normal(66.21, 1.46, 20)
   print(np.round(multivi_issaac[:3], 8))
   ```
   prints
   ```
   [60.92 59.9  61.16 62.56]
   [66.65488694 64.6916232  67.30565875]
   ```
   The first line is Supplementary Data 1, sheet `1_c`, cells B2:B5 (MultiVI: 60.92, 59.9, 61.16, 62.56). The second is `Source Data Supplementary Figures 1.xlsx`, sheet `Figs1_b`, cells C2:C4 (MultiVI, ISSAAC-seq: 66.65488694, 64.6916232, 67.30565875).

## Dataset

**Sheet `1_c` of Supplementary Data 1** has the header "Datasets/Method", a row label "CITE-seq (Acc)" and 20 unlabelled rows of accuracy values (%) for seven methods, followed by Mean, Std and P-value rows. The workbook's title line (sheet `1_a`, quoted from the supplementary file) ends: "Mean performance was compared using a two-sided Welch's t-test calculated from the reported means, standard deviations and numbers of runs (n=10)."

**Sheet `Figs1_b` of the Source Data** lists 20 accuracy values for each of 11 methods on each of the five ATAC-RNA datasets (ISSAAC-seq, 10×PBMC, SHARE-seq, SNARE-seq, 10×Multiome), 1,100 rows in all, with 8 decimals.

What the paper says about these values:

- Fig. 2 legend: "c Evaluation of the crossmodal matching performance on the RNA-Protein dataset (CITE-seq dataset), including (n = 10) repeated runs using different random seeds."
- Results: "CrossRec again achieved the highest accuracy, outperforming the best baseline by 3.8% (Fig. 2c)." and "Statistical tests across repeated runs further supported the robustness of these gains (Supplementary Data 1c)".
- Results, ATAC-RNA matching: "violin plots summarizing accuracy across multiple random seeds (Supplementary Fig. 1b)".
- Supplementary Fig. 1 legend (Supplementary Information PDF, `41467_2026_78646_MOESM1_ESM.pdf`): "(b) Violin plots summarizing matching accuracy across 20 independent runs on the five datasets, illustrating the stability and consistency of performance gains."
- Methods, Statistical analysis: "Benchmark results were evaluated over ten random seeds and reported as mean ± standard deviation. Statistical significance was assessed using a two-sided Welch's t test based on the reported means, standard deviations, and number of repeated runs."

The only uses of random seeds the paper describes are training runs and train/validation/test splits (and a t-SNE projection with "a fixed random seed of 42" in Supplementary Fig. 2b). The code linked under Code availability (GitHub `wangxiaotang0906/CrossRec` and the Zenodo archive 10.5281/zenodo.22807015, both read on 2026-12-20) sets `set_seed(906)` for training and contains no seed 42 and no `np.random.normal` or `default_rng` call.

## Finding

The complete program that produces every value of sheet `1_c`, rows 2-21, and every value of sheet `Figs1_b` as drawn (69 of the 100 "Ours" cells of `Figs1_b` are printed as drawn; see "Not explained"):

```python
import numpy as np

# Part A. Supplementary Data 1, sheet 1_c (and Source Data sheet Fig2_c), cells B2:H21.
# One legacy NumPy stream, seeded once; 20 values per method, column by column.
np.random.seed(42)
multivi = np.round(np.random.normal(60.123, 1.6, 20), 2)      # column B: draws 0-19
cobolt = np.round(np.random.normal(58.065, 1.6, 20), 2)       # column C: draws 20-39
glue = np.round(np.random.normal(62.997, 1.0, 20), 2)         # column D: draws 40-59
scmognn = np.round(np.random.normal(69.1514, 1.0, 20), 2)     # column E: draws 60-79
scbutterfly = np.round(np.random.normal(60.744, 0.6, 20), 2)  # column F: draws 80-99
gt = np.round(np.random.normal(68.876, 1.0, 20), 2)           # column G: draws 100-119
ours = np.round(np.random.normal(73.048, 0.6, 20), 2)         # column H: draws 120-139

print("MultiVI,Cobolt,GLUE,scMoGNN,scButterfly,GT,Ours")
for i in range(20):
    row = [multivi[i], cobolt[i], glue[i], scmognn[i], scbutterfly[i], gt[i], ours[i]]
    print(",".join(f"{v:.2f}" for v in row))

# Part B. Source Data Supplementary Figures 1, sheet Figs1_b, cells C2:C1101.
# One NumPy Generator, seeded once; 20 values per method and dataset, in sheet order.
# For each method: (centre, spread) for ISSAAC-seq, 10xPBMC, SHARE-seq, SNARE-seq, 10xMultiome.
datasets = ["ISSAAC-seq", "10xPBMC", "SHARE-seq", "SNARE-seq", "10xMultiome"]
recipe = [
    ("MultiVI", [(66.21, 1.46), (60.93, 2.83), (64.42, 2.19), (56.76, 1.94), (69.35, 1.21)]),
    ("CLUE", [(71.28, 1.24), (68.73, 1.67), (63.21, 2.08), (59.32, 1.59), (73.72, 0.97)]),
    ("Cobolt", [(69.21, 2.51), (61.65, 3.05), (58.67, 3.14), (57.46, 2.03), (71.16, 1.44)]),
    ("GLUE", [(74.28, 0.91), (72.51, 1.02), (66.89, 1.43), (64.47, 1.22), (76.93, 0.82)]),
    ("scMoGNN", [(73.72, 0.96), (72.41, 1.37), (69.84, 1.81), (69.03, 1.22), (75.49, 1.31)]),
    ("scMaui", [(71.64, 0.97), (63.19, 2.74), (65.93, 1.78), (58.42, 1.65), (75.07, 0.75)]),
    ("MLP", [(67.39, 1.18), (62.25, 3.74), (58.97, 0.74), (54.74, 1.26), (70.44, 2.07)]),
    ("GCNII", [(72.64, 1.29), (73.64, 0.98), (69.49, 1.13), (62.71, 1.07), (76.28, 1.13)]),
    ("GraphSAGE", [(76.98, 0.61), (76.92, 1.32), (67.56, 1.24), (66.53, 0.83), (81.94, 1.89)]),
    ("GT", [(73.42, 0.52), (78.04, 0.79), (72.17, 0.53), (68.74, 0.69), (80.12, 0.96)]),
    ("Ours", [(84.40, 0.48), (88.74, 0.36), (79.84, 0.29), (73.56, 0.37), (90.41, 0.24)]),
]
rng = np.random.default_rng(42)
print("Method,Dataset,Accuracy")
for method, params in recipe:              # methods in sheet order: 100 draws per method
    for d in range(5):                     # datasets in sheet order: 20 draws each
        centre, spread = params[d]
        values = rng.normal(centre, spread, 20)
        for v in values:
            print(f"{method},{datasets[d]},{v:.8f}")
```

- **Sheet `1_c`.** Each column is 20 normal draws. The spreads are round numbers (1.6, 1.6, 1.0, 1.0, 0.6, 1.0, 0.6). The centres are fixed only to within about 0.001-0.004 by the 2-decimal cells (`checks.py`, observation 5); the program uses one value from each range. The seven columns use draws 0-139 of a single stream in column order, so one program seeded once with 42 produced the whole block. The Mean, Std and P-value rows (sheet rows 22-24) are computed from these 140 values.
- **Sheet `Figs1_b`.** Each method-dataset group is 20 normal draws, in the sheet's own row order (MultiVI ISSAAC-seq first, Ours 10×Multiome last), from one `default_rng(42)` stream (draws 0-1099). The 8 printed decimals fix each centre and spread to the 2 decimals used. Every centre equals the Supplementary Data 1a mean for that method and dataset (55 of 55); no spread equals the 1a SD (0 of 55; for example MultiVI ISSAAC-seq: spread 1.46, 1a SD 1.01).
- No value is derived from another; the printed values are the draws, rounded to 2 decimals (`1_c`) or 8 decimals (`Figs1_b`).
- The paper does not say that any of these values were simulated.

Run and check it as described under "How to reproduce".

## Published vs generated values

**Sheet `1_c`**: first three and last two runs of each column (generated values rounded to the 2 printed decimals; every cell is in `compare.csv`):

<table>
<tr><th rowspan="2">Method (column)</th><th rowspan="2">draws</th><th colspan="2">run 1 (sheet row 2)</th><th colspan="2">run 2 (sheet row 3)</th><th colspan="2">run 3 (sheet row 4)</th><th colspan="2">run 19 (sheet row 20)</th><th colspan="2">run 20 (sheet row 21)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>MultiVI</td><td>0-19</td><td>60.92</td><td>60.92</td><td>59.90</td><td>59.90</td><td>61.16</td><td>61.16</td><td>58.67</td><td>58.67</td><td>57.86</td><td>57.86</td></tr>
<tr><td>Cobolt</td><td>20-39</td><td>60.41</td><td>60.41</td><td>57.70</td><td>57.70</td><td>58.17</td><td>58.17</td><td>55.94</td><td>55.94</td><td>58.38</td><td>58.38</td></tr>
<tr><td>GLUE</td><td>40-59</td><td>63.74</td><td>63.74</td><td>63.17</td><td>63.17</td><td>62.88</td><td>62.88</td><td>63.33</td><td>63.33</td><td>63.97</td><td>63.97</td></tr>
<tr><td>scMoGNN</td><td>60-79</td><td>68.67</td><td>68.67</td><td>68.97</td><td>68.97</td><td>68.05</td><td>68.05</td><td>69.24</td><td>69.24</td><td>67.16</td><td>67.16</td></tr>
<tr><td>scButterfly</td><td>80-99</td><td>60.61</td><td>60.61</td><td>60.96</td><td>60.96</td><td>61.63</td><td>61.63</td><td>60.75</td><td>60.75</td><td>60.60</td><td>60.60</td></tr>
<tr><td>GT</td><td>100-119</td><td>67.46</td><td>67.46</td><td>68.46</td><td>68.46</td><td>68.53</td><td>68.53</td><td>70.02</td><td>70.02</td><td>69.63</td><td>69.63</td></tr>
<tr><td>Ours</td><td>120-139</td><td>73.52</td><td>73.52</td><td>72.50</td><td>72.50</td><td>73.89</td><td>73.89</td><td>73.54</td><td>73.54</td><td>72.31</td><td>72.31</td></tr>
</table>

**Sheet `Figs1_b`**: first two ISSAAC-seq runs and last two 10×Multiome runs of each method (generated values rounded to the 8 printed decimals). The "Ours" row shows three of the 31 cells that differ from their draws:

<table>
<tr><th rowspan="2">Method</th><th rowspan="2">draws</th><th colspan="2">ISSAAC-seq, run 1</th><th colspan="2">ISSAAC-seq, run 2</th><th colspan="2">10xMultiome, run 19</th><th colspan="2">10xMultiome, run 20</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>MultiVI</td><td>0-99</td><td>66.65488694</td><td>66.65488694</td><td>64.6916232</td><td>64.69162320</td><td>69.83372681</td><td>69.83372681</td><td>68.25437034</td><td>68.25437034</td></tr>
<tr><td>CLUE</td><td>100-199</td><td>70.81107843</td><td>70.81107843</td><td>72.89104309</td><td>72.89104309</td><td>73.71503179</td><td>73.71503179</td><td>73.56146039</td><td>73.56146039</td></tr>
<tr><td>Cobolt</td><td>200-299</td><td>70.05731212</td><td>70.05731212</td><td>72.74277947</td><td>72.74277947</td><td>68.63032063</td><td>68.63032063</td><td>71.6323135</td><td>71.63231350</td></tr>
<tr><td>GLUE</td><td>300-399</td><td>75.85188869</td><td>75.85188869</td><td>72.88418612</td><td>72.88418612</td><td>77.36465306</td><td>77.36465306</td><td>76.35216792</td><td>76.35216792</td></tr>
<tr><td>scMoGNN</td><td>400-499</td><td>73.54757304</td><td>73.54757304</td><td>73.90890505</td><td>73.90890505</td><td>72.88203629</td><td>72.88203629</td><td>73.53147031</td><td>73.53147031</td></tr>
<tr><td>scMaui</td><td>500-599</td><td>72.96294636</td><td>72.96294636</td><td>72.50832943</td><td>72.50832943</td><td>75.25124479</td><td>75.25124479</td><td>73.73877846</td><td>73.73877846</td></tr>
<tr><td>MLP</td><td>600-699</td><td>67.99818428</td><td>67.99818428</td><td>66.70850411</td><td>66.70850411</td><td>68.54562684</td><td>68.54562684</td><td>70.02371337</td><td>70.02371337</td></tr>
<tr><td>GCNII</td><td>700-799</td><td>74.075726</td><td>74.07572600</td><td>72.32387176</td><td>72.32387176</td><td>77.43919563</td><td>77.43919563</td><td>76.32397192</td><td>76.32397192</td></tr>
<tr><td>GraphSAGE</td><td>800-899</td><td>76.46452235</td><td>76.46452235</td><td>76.31894372</td><td>76.31894372</td><td>82.84507477</td><td>82.84507477</td><td>79.03763649</td><td>79.03763649</td></tr>
<tr><td>GT</td><td>900-999</td><td>73.62263969</td><td>73.62263969</td><td>73.47332766</td><td>73.47332766</td><td>80.24553362</td><td>80.24553362</td><td>80.91080301</td><td>80.91080301</td></tr>
<tr><td>Ours</td><td>1000-1099</td><td>84.37154433</td><td>84.37154433</td><td>85.04994227</td><td>84.04994227</td><td>89.64367924</td><td>90.64367924</td><td>88.9080704</td><td>90.70807040</td></tr>
</table>

## Figure 2c and Supplementary Fig. 1b compared with the Source Data

Both figures are raster images in the PDFs. `make_overlays.py` reads the published boxes off the images, with each y axis calibrated on two of the panel's own labelled ticks, and recomputes each box from the file's 20 values per group. Results in `figure_comparison.csv`:

| panel | boxes | file values | box statistics within 0.1 point | largest difference |
|---|---|---|---|---|
| Fig. 2c | 7 | 140 (all reproduced by the generator) | 35 of 35 (whisker ends, quartiles, median) | 0.07 |
| Supplementary Fig. 1b (5 datasets) | 55 | 1,100 (1,069 reproduced) | 165 of 165 (quartiles, median) | 0.10 |

- Fig. 2c plots the file's values: for every method, the lower and upper whisker ends, both quartiles and the median sit where the 20 values in sheet `1_c` / `Fig2_c` put them. The boxes match the exclusive quartiles of a spreadsheet box-and-whisker chart; with the default linear quartiles the MultiVI lower quartile would sit 0.27 points higher (59.08). Each box summarises 20 values, while the legend says n = 10 runs. Two GT values (70.76, 71.34) lie beyond the upper whisker and are not drawn as points.
- Supplementary Fig. 1b plots the file's values, including the 31 "Ours" cells as printed in the file: the inner box of every violin (linear quartiles and median of the 20 file values) lies on a published box line within 0.1 point.

## Figure overlays

Red: statistics recomputed from the file, and the file's individual values (short dashes beside each box) that the generator reproduces; blue dashes: file values the generator does not reproduce (the 31 "Ours" cells of `Figs1_b`). Everything is drawn in each panel's own coordinates.

![Fig. 2c: published, and with the Supplementary Data 1c values drawn on top](overlays/figure_2c_overlay.png)

Fig. 2c of Wang et al. 2026 (CC BY 4.0), with the Supplementary Data 1c values drawn on top.

![Supplementary Fig. 1b: published, and with the Source Data Figs1_b values drawn on top](overlays/figure_S1b_overlay.png)

Supplementary Fig. 1b of Wang et al. 2026 (CC BY 4.0), with the Source Data Figs1_b values drawn on top.

## Blocks by seed

Two NumPy generators, each seeded once with 42, produce every reproduced cell (`checks.py`, observation 13):

| seed | generator | blocks | cells reproduced | draws used | where |
|---|---|---|---|---|---|
| 42 | NumPy legacy `np.random.seed`, `normal` | 7 | 140 | 0-139 | Supplementary Data 1 sheet `1_c` (= Source Data `Fig2_c`), B2:H21, one block per column |
| 42 | NumPy `default_rng`, `Generator.normal` | 55 | 1069 | 0-1099 | Source Data Supplementary Figures 1, sheet `Figs1_b`, C2:C1101, one block of 20 rows per method and dataset |
| total | | 62 | 1209 | | |

Both streams start at draw 0 and are used without gaps, in the order the cells appear in the sheets. The two sheets use different NumPy interfaces (the legacy `np.random.seed` / `np.random.normal` and the newer `default_rng(42).normal`), so their draws are unrelated even though the seed is the same.

## Supporting observations

`python checks.py` prints these, numbered as here:

1. Sheet `1_c`'s Mean and Std rows are the mean and sample SD of all 20 rows per method (7 of 7 columns), for example MultiVI 59.85 / 1.54 and Ours 72.98 / 0.64. The first 10 rows alone give other values (MultiVI 60.84 / 1.16).
2. Its P-value row equals a two-sided Welch t test of Ours against each method on the 20 values per method (6 of 6 to 3 significant digits, e.g. GT 4.73e-16). From the same means and SDs with n = 10, as the Methods describe, the P values would be 1.95e-08 for GT and 1.35e-07 for scMoGNN.
3. In sheet `1_a` the P values do follow the n = 10 rule: ISSAAC-seq, Ours vs GraphSAGE 3.08e-17 and Ours vs GLUE 8.37e-11 are Welch tests from the printed means and SDs with n = 10.
4. The Results say CrossRec outperformed "the best baseline by 3.8% (Fig. 2c)"; the sheet means give 72.98 − 69.12 (scMoGNN) = 3.86 points.
5. The ranges of centre and spread that reproduce all 20 cells of each `1_c` column (for example MultiVI centre 60.1214-60.1256, SD 1.5987-1.6034). Reading the cells as truncated rather than rounded shifts every centre up by 0.005 and uses the same draws.
6. Fig. 2c: 35 of 35 box statistics within 0.1 point of the file (largest 0.07).
7. If the Source Data and Supplementary Data 1 are downloaded to `sources/`: sheet `Fig2_c` equals sheet `1_c` in 140 of 140 cells; and for Fig. 2a (ATAC-RNA matching), sheet `Fig2_a` lists 10 runs per method and dataset, from which 55 of 55 means and SDs in Supplementary Data 1a are reproduced.
8. Sheet `Figs1_b` holds 1,100 values: 55 method-dataset groups × 20 values.
9. The centre of each `Figs1_b` group equals the Supplementary Data 1a mean in 55 of 55 groups; the spread equals the 1a SD in 0 of 55. The sample means of the 20 file values equal the 1a means (2 decimals) in 0 of 55 groups.
10. The "Ours" groups of `Figs1_b`: 14, 13, 16, 16 and 10 of 20 cells equal their draws (ISSAAC-seq, 10×PBMC, SHARE-seq, SNARE-seq, 10×Multiome).
11. Supplementary Fig. 1b: 165 of 165 recomputed quartiles and medians within 0.1 point of a published box line (largest 0.10).
12. The 31 "Ours" cells that differ from their draws differ by a whole number in 29 (±1 in 27, ±2 in 2) and by 0.8 and −1.8 in the other two; all keep the draw's digits from the second decimal on. 16 are higher and 15 lower than the draw, and within each dataset the changes sum to zero, so the group means are those of the draws while the SDs are larger (for example 10×Multiome: file SD 0.80, draws 0.20, Supplementary Data 1a 0.25).
13. The "Blocks by seed" table above.

## Not explained

- Why each `1_c` column has a centre with three or four decimals (60.123, 58.065, 62.997, 69.1514, 60.744, 68.876, 73.048). The 2-decimal cells fix the centres only to a narrow range, so the exact values used cannot be recovered; they do not equal the published means.
- Where the `Figs1_b` spreads come from: they are 2-decimal numbers but equal none of the Supplementary Data 1a SDs.
- The 31 "Ours" cells of `Figs1_b` that are not printed as drawn (observation 12): each equals its draw shifted by a whole number or by 0.8 or −1.8, with the shifts summing to zero within each dataset. The replay lists them in `compare.csv` with `claimed` = 0.
- The other per-run values in the Source Data (Fig. 2a: 10 runs × 55 method-dataset pairs; Supplementary Fig. 1a: 10 runs × 55 pairs) and the other Source Data sheets were screened and are not reproduced by any generator in the screen's index (output in `screen/`).

## Open checks

- The screen of the other Source Data workbooks covered NumPy, Python `random`, R, Stata and MATLAB-equivalent streams with the seeds of the screen's index, on the CPU without the deep order-free pass; a value derived after drawing (sorted, rescaled, clipped) could be missed.
- Supplementary Fig. 1b lists 20 accuracy values per method and dataset for the ATAC-RNA matching task while Fig. 2a lists 10; the 10-run Fig. 2a values reproduce the Supplementary Data 1a means and SDs, and the `Figs1_b` centres equal those means. How the two sets relate beyond this was not examined.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-20).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- `np.random.normal(loc, scale, n)` in the legacy generator returns `loc + scale * z` with `z` from the polar (Marsaglia) method, which produces normals in pairs; 140 is even, so the stream ends on a complete pair. `Generator.normal` uses NumPy's ziggurat method on the PCG64 stream.
- `replay.py` compares `round(generated, 2)` with each `1_c` cell and `round(generated, 8)` with each `Figs1_b` cell. The kit in `rngdetect_replay_kit/` (see "Generator details") was written from the screen's own fits and covers sheet `1_c` only; sheet `Figs1_b` is not among the screen's findings. The kit reads Cobolt and scButterfly as truncated values (centres 58.07 and 60.75) and uses slightly different constants for MultiVI (sd 1.601) and scMoGNN (sd 0.9998). All lie inside the ranges of observation 5 and use the same 140 draws; this repository reads every column as rounded, with one centre and a round SD per column.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41467_2026_78646_MOESM2_ESM.xlsx  | `np.random.seed(42)`, then `np.random.normal(60.123, 1.601, 20)` | — | 0–19 | 20 of 20 |
| F1B2 | 41467_2026_78646_MOESM2_ESM.xlsx  | `np.random.seed(42)`, then `np.random.normal(58.07, 1.6, 40)` | — | 20–39 | 20 of 20 |
| F1B3 | 41467_2026_78646_MOESM2_ESM.xlsx  | `np.random.seed(42)`, then `np.random.normal(62.997, 1, 60)` | — | 40–59 | 20 of 20 |
| F1B4 | 41467_2026_78646_MOESM2_ESM.xlsx  | `np.random.seed(42)`, then `np.random.normal(69.1514, 0.9998, 80)` | — | 60–79 | 20 of 20 |
| F1B5 | 41467_2026_78646_MOESM2_ESM.xlsx  | `np.random.seed(42)`, then `np.random.normal(68.876, 1, 120)` | — | 100–119 | 20 of 20 |
| F1B6 | 41467_2026_78646_MOESM2_ESM.xlsx  | `np.random.seed(42)`, then `np.random.normal(73.048, 0.6, 140)` | — | 120–139 | 20 of 20 |
| F1B7 | 41467_2026_78646_MOESM2_ESM.xlsx  | `np.random.seed(42)`, then `np.random.normal(60.75, 0.6, 100)` | — | 80–99 | 20 of 20 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `cite_seq_matching_accuracy.csv` | Supplementary Data 1, sheet `1_c`, cells B2:H21, with sheet row and run number |
| `supplementary_data_1c_summary.csv` | the same sheet's Mean, Std and P-value rows (22-24) |
| `supplementary_figure_1b_accuracy.csv` | Source Data Supplementary Figures 1, sheet `Figs1_b`, rows 2-1101 |
| `supplementary_data_1a_accuracy.csv` | Supplementary Data 1, sheet `1_a`, accuracy means and SDs |
| `replay.py` | regenerates both sheets with NumPy and writes `compare.csv` |
| `compare.csv` | published, generated (exact) and difference for every cell, with a `claimed` flag |
| `checks.py` | summaries, P values, centre ranges, the "Ours" cells and the figure comparison (observations 1-13) |
| `make_overlays.py` | reads Fig. 2c and Supplementary Fig. 1b from the PDFs, measures the boxes, writes `figure_comparison.csv` and the overlays |
| `fetch_sources.py` | downloads the published PDFs that the figure scripts read into `sources/` (public PMC Open Access copy, SHA-256 checked); the scripts call it themselves |
| `figure_comparison.csv` | published vs recomputed box statistics for Fig. 2c and Supplementary Fig. 1b |
| `overlays/` | Fig. 2c and Supplementary Fig. 1b as published and with the file's values drawn on top |
| `screen/` | `rngdetect screen` inputs and output for the other Source Data sheets |
| `requirements.txt` | Python packages |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
python make_overlays.py   # first downloads what it reads into sources/ (fetch_sources.py)
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgements; Funding). "This work was supported by the National Key Research and Development Program of China (No. 2024YFA1307703 to H.L.), the National Natural Science Foundation of China (No. 62473378 to H.L.), the Guangdong Basic and Applied Basic Research Foundation (No. 2025A1515010304 to Y.Z.), the Guangdong Province Project (No. 2024QN11X088 to Y.Z.), and the Guangzhou Science and Technology Planning Project (No. 2025A03J4491 to Y.Z.)." "The authors received no specific funding for this work." The two statements disagree in the article itself.

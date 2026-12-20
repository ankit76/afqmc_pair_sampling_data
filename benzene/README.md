# Cholesky score distributions in benzene

Figure 3 shows the number of Cholesky vectors per decade of the RMS score $s_\gamma$ for benzene/cc-pVQZ. The HF scores include only exchange. The CISD scores also include singles and doubles contributions. Each histogram includes all 2,688 vectors.

- [counts.csv](counts.csv) gives the bin edges in hartree and the plotted bar heights (`HF_count` and `CISD_count`). Each bin includes its lower edge. The last bin also includes its upper edge.
- [paired_scores.csv](paired_scores.csv) lists the HF and CISD scores in hartree side by side for each original zero-based Cholesky index.

## Reproducing the histograms

Each trial guided a separate simulation with 200 restricted walkers. We recorded five equilibrated populations two blocks apart. For each vector, we averaged the walker-weighted second moments over the five populations before taking the square root. The [HF](hf_second_moments.npz) and [CISD](second_moments.npz) archives each contain one row per population and one column per Cholesky index, in the same order as the individual scores.

```python
import numpy as np

edges = 10.0 ** np.arange(-9, 1)
for trial, path in [("HF", "hf_second_moments.npz"), ("CISD", "second_moments.npz")]:
    with np.load(path) as archive:
        scores = np.sqrt(archive["second_moments_ha2"].mean(axis=0))
    counts, _ = np.histogram(scores, bins=edges)
    print(trial, counts)
```

## CISD example

The example uses the original ideal hexagon with C–C and C–H distances of 1.39 and 1.09 Å, respectively. Six carbon $1s$ orbitals are frozen. The calculation measures the CISD guide energy with a compression tolerance of 0.01. The archived calibration selected 150 vectors for the deterministic head and 16,384 walker–Cholesky pairs per evaluation for the tail. [Input](example/benzene.py) · [Calibration output](example/calibration.json) · [PySCF output excerpt](example/pyscf.out)

The [ranked CISD contributions](contributions.csv) include head membership and conditional tail probabilities. The `hf_reference_score_ha` column contains CISD scores evaluated on the initial HF walker. For the HF histogram, use `HF_s_gamma_Ha` in [paired_scores.csv](paired_scores.csv).

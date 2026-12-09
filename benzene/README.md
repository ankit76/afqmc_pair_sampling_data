# Sampling Cholesky contributions in benzene

Figure 3 plots `rms_ha` against `rank` for benzene/cc-pVQZ. The CSV also gives the original zero-based Cholesky index, membership in the deterministic head, and the conditional sampling probability within the tail. The score measures the size of a sampled local-energy contribution and has units of hartree. [Ranked contributions](contributions.csv)

The original calibration collected the walker-weighted second moment of each contribution for five equilibrated populations of 200 walkers. The following reconstructs the plotted ordinate in descending order from those five populations. [Population second moments](second_moments.npz)

```python
import numpy as np

with np.load("second_moments.npz") as archive:
    scores = np.sqrt(archive["second_moments_ha2"].mean(axis=0))
ranked_scores = np.sort(scores)[::-1]
```

The example uses the original ideal hexagon with C–C and C–H distances of 1.39 and 1.09 Å, respectively. Six carbon $1s$ orbitals are frozen. It measures the CISD guide energy with a compression tolerance of 0.01. In the archived calibration, 150 of 2,688 vectors entered the deterministic head, and 16,384 walker–Cholesky pairs sampled the tail per evaluation. The JSON contains the sampling and tuning settings from that calibration. [Input](example/benzene.py) · [Calibration output](example/calibration.json) · [PySCF output excerpt](example/pyscf.out)

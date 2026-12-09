"""Retained rank of the connected RCCSD doubles matrix for ethane."""
from pathlib import Path

import numpy as np
from pyscf import cc, gto, scf

HERE = Path(__file__).resolve().parent
TOLERANCES = (0.1, 0.01, 0.001, 0.0001)

mol = gto.M(atom=str(HERE / "ethane.xyz"), unit="Angstrom", basis="cc-pvdz", verbose=5)
mf = scf.RHF(mol).run(conv_tol=1e-9)
trial = cc.CCSD(mf, frozen=2).run(conv_tol=1e-6, conv_tol_normt=1e-5)

# PySCF orders t2 as (i,j,a,b). Pair the indices as (i,a) and (j,b).
t2 = trial.t2
nocc, _, nvir, _ = t2.shape
kernel = (2 * t2 - t2.swapaxes(2, 3)).transpose(0, 2, 1, 3)
eigenvalues = np.linalg.eigvalsh(kernel.reshape(nocc * nvir, nocc * nvir))
weights = np.sort(eigenvalues**2)[::-1]
tail = np.r_[np.cumsum(weights[::-1])[::-1], 0.0]
discarded = np.sqrt(tail / tail[0])

print("epsilon    rank   rank/carbon")
for epsilon in TOLERANCES:
    rank = np.flatnonzero(discarded < epsilon)[0]
    print(f"{epsilon:7g} {rank:7d} {rank / 2:13.2f}")

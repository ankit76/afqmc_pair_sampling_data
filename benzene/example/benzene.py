"""Calibrate the CISD guide-energy sampler for benzene/cc-pVQZ."""

from pathlib import Path

import numpy as np
from pyscf import cc, gto, scf
from trot import AFQMC


HERE = Path(__file__).resolve().parent
CC_ANGSTROM = 1.39
CH_ANGSTROM = 1.09
EPSILON = 0.01


atoms = []
for angle in np.deg2rad(np.arange(6) * 60.0):
    direction = np.array([np.cos(angle), np.sin(angle), 0.0])
    atoms.extend([("C", CC_ANGSTROM * direction), ("H", (CC_ANGSTROM + CH_ANGSTROM) * direction)])

mol = gto.M(atom=atoms, unit="Angstrom", basis="cc-pvqz", max_memory=200_000, verbose=5)
mf = scf.RHF(mol).run()
trial = cc.CCSD(mf, frozen=6).run(conv_tol=1e-7, conv_tol_normt=1e-5, max_cycle=100)

# The figure scores contributions to the CISD local energy.

af = AFQMC(
    trial,
    estimator="guide",
    compression=EPSILON,
    pair_sampling=True,
    n_walkers=200,
    n_eql_blocks=50,
    n_blocks=500,
    dt=0.005,
    seed=42,
)
af.walker_kind = "restricted"
af.n_prop_steps = 50
energy, se = af.kernel(sample_dir=HERE / "samples")
print(f"AFQMC/CISD = {energy:.10f} +/- {se:.10f} Ha")

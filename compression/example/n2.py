"""N2 compression sweep, one bond length and one tolerance."""

from pathlib import Path

import numpy as np
from pyscf import cc, gto, scf
from trot import AFQMC
from trot.stat_utils import gamma_analysis_ratio, reject_outliers


HERE = Path(__file__).resolve().parent
BOND_BOHR = 2.118
EPSILON = 0.01


mol = gto.M(
    atom=[("N", (0, 0, -BOND_BOHR / 2)), ("N", (0, 0, BOND_BOHR / 2))],
    unit="Bohr", basis="cc-pvdz", spin=0, verbose=5,
)
mf = scf.UHF(mol).run(level_shift=0.5)
for _ in range(2):
    orbitals = mf.stability(external=True)[0]
    mf = mf.newton().run(orbitals, mf.mo_occ)

trial = cc.UCCSD(mf, frozen=2).run()

af = AFQMC(
    trial,
    estimator="ptccsd",
    compression=EPSILON,
    pair_sampling=True,
    measure_guide_energy=True,
    n_walkers=200,
    n_eql_blocks=50,
    n_blocks=1000,
    dt=0.005,
    seed=32001,
)
af.walker_kind = "restricted"
af.n_prop_steps = 50
energy, se = af.kernel(sample_dir=HERE / "samples")
print(f"AFQMC/PTCCSD = {energy:.10f} +/- {se:.10f} Ha")

# The paper applies the standalone CISD block filter to the guide series.
result = af.qmc_result
blocks = np.column_stack((result.guide_block_energies, result.guide_block_weights))
kept, _ = reject_outliers(blocks, obs=0)
guide = gamma_analysis_ratio(kept[:, 0], kept[:, 1], print_q=False)
print(f"AFQMC/CISD   = {guide['mu']:.10f} +/- {guide['se_gamma']:.10f} Ha "
      f"({len(kept)}/{len(blocks)} blocks)")

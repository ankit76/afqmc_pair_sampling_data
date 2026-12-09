"""W4-17 water in the full cc-pVTZ basis, with paired CISD and PT energies."""

from pathlib import Path

from pyscf import cc, gto, scf
from trot import AFQMC


HERE = Path(__file__).resolve().parent
EPSILON = 0.01
GEOMETRY = """
O   0.000000   0.000000   0.117790
H   0.000000   0.755453  -0.471161
H   0.000000  -0.755453  -0.471161
"""


mol = gto.M(atom=GEOMETRY, unit="Angstrom", basis="cc-pvtz", verbose=5)
mf = scf.RHF(mol).run(conv_tol=1e-9, max_cycle=500, level_shift=0.4)
for _ in range(2):
    orbitals = mf.stability()[0]
    mf = mf.newton().run(orbitals, mf.mo_occ)

trial = cc.CCSD(mf, frozen=1).run(conv_tol=1e-7, conv_tol_normt=1e-5)
print(f"RCCSD(T) total energy = {trial.e_tot + trial.ccsd_t():.10f} Ha")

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
    seed=67000,
)
af.walker_kind = "restricted"
af.n_prop_steps = 50
energy, se = af.kernel(sample_dir=HERE / "samples")
print(f"AFQMC/PTCCSD = {energy:.10f} +/- {se:.10f} Ha")
result = af.qmc_result
print(f"AFQMC/CISD   = {result.guide_mean_energy:.10f} +/- {result.guide_stderr_energy:.10f} Ha")

"""Compressed PT-CCSD with a CISD guide for the ethylene dimer."""

from pathlib import Path
from time import perf_counter

from pyscf import cc, gto, scf
from trot import AFQMC


HERE = Path(__file__).resolve().parent
EPSILON = 0.01


mol = gto.M(atom=str(HERE / "ethylene_dimer.xyz"), unit="Angstrom", basis="cc-pvdz", verbose=5)
mf = scf.RHF(mol).run(level_shift=0.2)
for _ in range(2):
    orbitals = mf.stability()[0]
    mf = mf.newton().run(orbitals, mf.mo_occ)

trial = cc.CCSD(mf, frozen=4)
trial.direct = True
trial.conv_tol = 1e-7
trial.conv_tol_normt = 1e-6
eris = trial.ao2mo()
trial.kernel(eris=eris)

# Figure 5 times (T) with transformed integrals already available.
start = perf_counter()
triples = trial.ccsd_t(eris=eris)
print(f"(T) elapsed = {perf_counter() - start:.3f} s")
print(f"RCCSD(T) total energy = {trial.e_tot + triples:.10f} Ha")
del eris

# The PT energy supplies the population-control shift in this timing run.

af = AFQMC(
    trial,
    estimator="ptccsd",
    compression=EPSILON,
    pair_sampling=True,
    n_walkers=200,
    n_eql_blocks=50,
    n_blocks=1000,
    dt=0.005,
    seed=864202,
)
af.walker_kind = "restricted"
af.n_prop_steps = 50
af.stage()  # Exclude trial and Hamiltonian preparation from the elapsed time.
start = perf_counter()
energy, se = af.kernel(sample_dir=HERE / "samples")
print(f"AFQMC/PTCCSD = {energy:.10f} +/- {se:.10f} Ha")
print(f"AFQMC elapsed after staging = {perf_counter() - start:.3f} s")

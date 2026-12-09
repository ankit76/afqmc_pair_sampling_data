"""Two separated hydrogen molecules in STO-6G."""

from pathlib import Path

from pyscf import cc, gto, scf
from trot import AFQMC


HERE = Path(__file__).resolve().parent
N_MOLECULES = 2
BOND_BOHR = 2.0
SPACING_BOHR = 100.0


atoms = []
for i in range(N_MOLECULES):
    x = i * SPACING_BOHR
    atoms.extend([("H", (x, 0, 0)), ("H", (x + BOND_BOHR, 0, 0))])

mol = gto.M(atom=atoms, unit="Bohr", basis="sto-6g", verbose=5)
mf = scf.RHF(mol).run()
trial = cc.CCSD(mf).run()
print(f"CCSD reference = {trial.e_tot:.10f} Ha")

# Measure the CISD guide and the connected PT estimator on the same walkers.
af = AFQMC(
    trial, measure_guide_energy=True,
    n_walkers=300, n_eql_blocks=50, n_blocks=500, seed=260511259,
)
af.kernel(sample_dir=HERE / "samples")

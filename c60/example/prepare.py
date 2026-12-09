"""Prepare a restricted FNO-CCSD trial for isomer 2 in cc-pVDZ on a CPU node."""
from pathlib import Path

from pyscf import cc, gto, mp, scf
from trot.staging import stage

HERE = Path(__file__).resolve().parent
GEOMETRY = HERE.parent / "geometries" / "isomer_0002.xyz"
CORE = 60
FNO_OCCUPATION = 0.01
EPSILON = 0.1

mol = gto.M(atom=str(GEOMETRY), unit="Angstrom", basis="cc-pvdz", verbose=5, max_memory=32_000)
mf = scf.RHF(mol).run(conv_tol=1e-10, max_cycle=200)

# Rotate into MP2 natural orbitals. CCSD excites into the retained virtual space.
mp2 = mp.MP2(mf, frozen=CORE).run(max_memory=160_000)
frozen, orbitals = mp2.make_fno(thresh=FNO_OCCUPATION, pct_occ=None)
del mp2
trial = cc.CCSD(mf, frozen=frozen, mo_coeff=orbitals)
trial.run(max_memory=600_000, conv_tol=1e-7, conv_tol_normt=1e-5, max_cycle=80, diis_space=6)

# Freeze the 60 carbon 1s orbitals in the Hamiltonian. All other orbitals
# remain available to the walkers, including the virtuals omitted from CCSD.
stage(trial, norb_frozen_core=CORE, compression=EPSILON, pair_sampling=True,
      cache=HERE / "isomer2.h5", overwrite=True)

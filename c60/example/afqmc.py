"""Measure the PT-CCSD energy of isomer 2 on four GPUs after prepare.py."""
from pathlib import Path

from trot import AFQMC
from trot.sharding import make_data_model_mesh

HERE = Path(__file__).resolve().parent

af = AFQMC.from_staged(
    HERE / "isomer2.h5", estimator="ptccsd",
    n_walkers=400, dt=0.005, n_eql_blocks=100, n_blocks=10_000, seed=42,
)
af.walker_kind = "restricted"
af.n_prop_steps = 50
mesh = make_data_model_mesh(n_data=2, n_model=2)
energy, se = af.kernel(mesh=mesh, sample_dir=HERE / "samples")
print(f"AFQMC/PTCCSD = {energy:.10f} +/- {se:.10f} Ha")

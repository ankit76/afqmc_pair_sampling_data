"""Measure the PT-CCSD energy of isomer 2 on four GPUs after prepare.py."""

from trot import AFQMC
from trot.sharding import make_data_model_mesh

af = AFQMC.from_staged(
    "isomer2.h5",
    n_walkers=400, n_eql_blocks=100, n_blocks=10_000, seed=42,
)
mesh = make_data_model_mesh(n_data=2, n_model=2)
af.kernel(mesh=mesh)

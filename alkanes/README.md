# Alkane eigenmode ranks

Figure 1 shows the retained rank per carbon atom for five all-trans alkanes, using frozen-core RCCSD/cc-pVDZ. Read `n_carbon`, `epsilon` and `rank_per_carbon` from [ranks.csv](ranks.csv).

The spectrum archive contains the signed eigenvalues of the connected doubles kernel, with keys `c02`, `c04`, `c06`, `c08` and `c10`. For each tolerance, the retained rank is the smallest $R$ for which the relative discarded Frobenius norm falls below $\epsilon$. [Eigenvalue spectra](KT_eigenvalues.npz)

The example reads the archived ethane geometry, freezes both carbon $1s$ orbitals, forms $K_{ia,jb}=2t_{ij}^{ab}-t_{ij}^{ba}$, and prints all four ranks. The original PySCF log gives the RHF and RCCSD energies. [Input](example/ethane.py) · [PySCF output excerpt](example/pyscf.out)

# C₆₀ isomer energies

Figure 9 shows isomers 1, 2 and 195. The XYZ coordinates are in angstrom, from the PBE-D3/def2-TZVP structures of Sure and co-workers. [Geometries](geometries/) · [C60ISO source](https://doi.org/10.1039/C7CP00735C)

Table 4 gives $E_i-E_1$ in kcal/mol. The absolute energies file contains the constituent R-FNO and U-FNO AFQMC estimates, along with the stochastic tensor contraction CC data. AFQMC uses a mode-compression tolerance of 0.1. The `fno_cutoff` column controls the virtual space used for the trial. The walkers retain the full valence orbital space. [Total energies](total_energies.csv) · [Table 4 values](relative_energies.csv)

All U-FNO estimates in Table 4 are final. At the 0.01 cutoff, we combined two independent runs per isomer by inverse-variance weighting, using 2,000 and 5,000 production blocks, respectively. At 0.003, we used one run per isomer, with 3,000 production blocks for isomer 1 and 4,500 each for isomers 2 and 195.

Relative-energy errors combine the independent isomer standard errors in quadrature. Differences for isomers 2 and 195 share the isomer-1 reference. The STC-CCSD(T) uncertainty covers conditional triples sampling only. The two literature columns are composite CBS estimates. [C60ISO](https://doi.org/10.1039/C7CP00735C) · [C60iso-17](https://doi.org/10.1021/acs.jpclett.6c01636)

The example is restricted isomer 2 in cc-pVDZ, with a 0.01 FNO occupation cutoff. From `example/`, run `python -u prepare.py | tee prepare.log` on a large-memory CPU node, then `python -u afqmc.py | tee run.log` on four GPUs with the staged `isomer2.h5` available. The original preparation retained 171 virtual orbitals for CCSD. AFQMC correlated 240 electrons in 780 orbitals. The preparation script sets the CCSD memory budget to 600 GB. [Preparation](example/prepare.py) · [AFQMC input](example/afqmc.py) · [Job 7212260 output excerpt](example/afqmc.out) · [PySCF output excerpt](example/pyscf.out)

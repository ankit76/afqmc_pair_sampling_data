# N₂ amplitude sources

Figure 10 shows eight curves at six bond lengths in cc-pVDZ. Both the CISD guide and the connected PT estimator use amplitudes from the indicated method. The data give each total energy, its reported standard error, the reference energy, and the error in kcal/mol. The reference is column 5 of the original N₂ energy table. [Figure data](n2_energies.csv) · [Reference dataset](https://github.com/ankit76/afqmc_cisd_data/tree/ccb895c10fd825172a267a9cd238d1ee399fe7f5/n2)

The UMP2 example uses zero singles and first-order doubles, the same stabilized UHF construction as the compression example, and full-rank pair sampling. CCSD and CC2 use the corresponding connected amplitudes. For optimized CISD, the guide uses the intermediate-normalized CI coefficients and the PT estimator uses their connected amplitudes. All runs use restricted walkers.

For the UMP2 case at 2.118 bohr, the archived output ends with the filtered CISD and PT values used in the figure. The guide’s running estimate in the log precedes its final block filtering. [Input](example/n2_mp2.py) · [Original output excerpt, seed 4106001](example/afqmc.out) · [PySCF output excerpt](example/pyscf.out)

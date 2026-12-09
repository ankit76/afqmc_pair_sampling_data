# Size extensivity

Figure 4 plots the error per molecule for separated H₂ and O₂ molecules in STO-6G. For H₂ the reference is the CCSD total at each size. For O₂ it is the number of copies times the monomer FCI energy. The AFQMC/CISD and AFQMC/PTCCSD estimates use a CISD guide. [Absolute and reference energies](energies.csv) · [Figure points and error bars](plotted_points.csv)

For $n$ copies, the ordinate is $627.5094740631(E_n-E_n^{\rm ref})/n$ kcal/mol. The error bar is the reported standard error in the total AFQMC energy multiplied by the same conversion factor and divided by $n$.

The example places two H₂ molecules 100 bohr apart with a bond length of 2 bohr. It measures both energies on one population of 300 walkers for 500 production blocks. In the original output, `guide_energy_ha` gives AFQMC/CISD and `pt2_mean_energy_ha` gives AFQMC/PTCCSD. The original calculation used a full-rank mode representation. The example uses the equivalent uncompressed dense tensors. [Input](example/h2.py) · [Original result](example/result.json) · [PySCF output excerpt](example/pyscf.out)

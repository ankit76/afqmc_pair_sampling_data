# Eigenmode compression

Figure 7 shows the shift from each estimator’s uncompressed N₂ energy at the same bond length in cc-pVDZ. Read `shift_vs_uncompressed_kcal_mol` for the ordinate and `stderr_kcal_mol` for its error bar. The shaded band has half-width `uncompressed_stderr_kcal_mol`. The separate column `shift_stderr_kcal_mol` combines the two independent errors in quadrature. [N₂ data](n2_energies.csv)

Table 2 uses 17 multireference W4-17 molecules in cc-pVTZ. The energies file includes the uncompressed baseline and all four positive tolerances for each molecule and estimator. Define $z_m=(E_{m,\epsilon}-E_{m,0})/\sqrt{s_{m,\epsilon}^2+s_{m,0}^2}$. The table reports $\sqrt{\langle z_m^2\rangle_m}$ and the number of molecules with $|z_m|>2$. [Absolute W4 MR energies](w4_mr_energies.csv) · [Table 2 values](w4_mr_summary.csv)

The N₂ example uses unrestricted CCSD amplitudes, two frozen $1s$ cores, restricted walkers, and a relative discarded-norm tolerance of 0.01 for both the CISD guide and the connected PT estimator. The guide supplies the population-control energy. The final line of the archived output contains the filtered values used in the figure. [Input](example/n2.py) · [Job 7141279 output excerpt](example/afqmc.out) · [PySCF output excerpt](example/pyscf.out)

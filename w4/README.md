# W4-17 benchmark

Figure 8 reports the total-energy and atomization-energy RMSEs in kcal/mol for 197 molecules with frozen-core CCSDT(Q)/cc-pVTZ references. The nonMR and MR subsets contain 180 and 17 molecules, respectively. The absolute-energy file includes the 11 isolated atoms and the restricted CCSD and CCSD(T) energies actually used in the figure. [Figure values and standard errors](rmse.csv) · [Species energies and compositions](species_energies.csv) · [W4Λ reference calculations](https://doi.org/10.1021/acs.jpca.3c08158)

In the data, `cisd` is AFQMC/CISD, `pt2` is AFQMC/PTCCSD with a CISD guide, and `pt2_hf` is AFQMC/PTCCSD with an HF guide. For AFQMC/HF*, molecular energies use `hf`, while atomization energies use `hf` for the molecules and `pt2_hf` for the atoms. Atomization is the sum of the atomic energies minus the molecular energy.

The covariance archive stores the molecule order in `names`. Its four matrices (`cisd`, `pt2`, `pt2_hf` and `hf_pt2_hf_atoms`) retain the covariance from shared atomic estimates, in (kcal/mol)². For RMSE $R$ over $n$ molecules with energy errors $d_i$, use $g_i=d_i/(nR)$ and $s_R=\sqrt{g^T Cg}$. The total-energy panel uses independent molecular variances. [Atomization covariances](atomization_covariance.npz)

Table 3 uses the BDE99, HAT707, ISOMER20 and SN13 reaction subsets. The reaction file gives each equation, its finite-basis reference, and the energies and errors for the six methods in the paper. [Reaction energies](reaction_energies.csv) · [Table 3 values](reaction_rmse.csv) · [Reaction covariance factors](reaction_covariance_factors.npz)

The reaction covariance factors give the signed stoichiometric matrix $N$ and the species standard errors $s$ for each method. Their shared-species covariance is $N\,\mathrm{diag}(s^2)N^T$.

The water example freezes O $1s$ and measures the CISD and PT energies on the same walkers. Job 7067524, task 0, produced the water energies in the figure. [Input](example/water.py) · [Original output excerpt](example/afqmc.out) · [PySCF output excerpt](example/pyscf.out)

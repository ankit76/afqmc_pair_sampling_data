# Scaling with system and basis set size

Figure 5 compares restricted (R) and unrestricted (U) references for polyene dimers in cc-pVDZ. The horizontal coordinate is the number of correlated electrons in the dimer. The upper panels show total energy errors against CCSDT(Q). The lower panels show dense and compressed AFQMC/PTCCSD times on one H100 PCIe GPU and the perturbative triples time on 64 Ice Lake CPU cores. [AFQMC data](polyene_afqmc.csv) · [CCSD(T) energies and triples timings](polyene_ccsd_t.csv) · [Power-law fits](polyene_fits.csv) · [Dimer geometry for the inset](decapentaene_dimer.xyz)

The AFQMC ordinate, `normalized_minutes`, includes fixed overhead. Only the production time is scaled to a target standard error of 0.5 kcal/mol. If $s$ is the observed error in kcal/mol, the plotted time is

$$
T_{\rm plot}=T_{\rm fixed}+T_{\rm production}(s/0.5)^2.
$$

The AFQMC fits use normalized production minutes alone. All fits omit the smallest dimer. The triples timings measure the $(T)$ correction with transformed integrals available. CPU trial preparation is excluded from the AFQMC timings.

Figure 6 uses `plotted_minutes` in the basis-set table. It compares restricted naphthalene and the unrestricted butadiene dimer in cc-pV$X$Z. The dense QZ butadiene run exceeded available memory, so that combination has no row. [Basis-set timings](basis_timings.csv)

The example uses the smallest restricted dimer, four frozen carbon cores and $\epsilon=0.01$. Its archived PT-CCSD energy is $-156.7105137857\ E_h$, with a standard error of $0.0002098891\ E_h$. The input times the triples correction with transformed integrals in memory and the AFQMC run after staging. The published timings use the historical H100 implementation and exclude CPU preparation. [Input](example/ethylene_dimer.py) · [Job 7302949 output excerpt](example/afqmc.out) · [PySCF output excerpt](example/pyscf.out)

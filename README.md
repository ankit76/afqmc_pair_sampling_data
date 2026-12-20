# Data for _Scaling up auxiliary field quantum Monte Carlo based on coupled cluster trial wave functions_

Numerical data and example calculations for the AFQMC / CCSD paper. Each directory contains the data for a manuscript section and one representative calculation with a corresponding output. The examples use the AFQMC package [`trot`](https://github.com/ankit76/trot/).

| Paper                | Data                                                  | Example calculation                                                                        |
| -------------------- | ----------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| Fig. 1               | [Alkane eigenmode ranks](alkanes/)                    | [Ethane RCCSD doubles spectrum](alkanes/example/ethane.py)                                 |
| Fig. 3               | [HF and CISD Cholesky score histograms](benzene/)     | [Benzene CISD pair sampler calibration](benzene/example/benzene.py)                        |
| Fig. 4               | [Size extensivity](size_extensivity/)                 | [Two separated H2 molecules](size_extensivity/example/h2.py)                               |
| Figs. 5–6            | [System and basis size scaling](scaling/)             | [Restricted ethylene dimer](scaling/example/ethylene_dimer.py)                             |
| Fig. 7 and Table 2   | [Eigenmode compression](compression/)                 | [N2](compression/example/n2.py)                                                            |
| Fig. 8 and Table 3   | [W4-17 total, atomization and reaction energies](w4/) | [Water in cc-pVTZ](w4/example/water.py)                                                    |
| Fig. 9 and Table 4   | [C60 isomer geometries and energies](c60/)            | [FNO trial preparation](c60/example/prepare.py) and [four-GPU AFQMC](c60/example/afqmc.py) |
| Fig. 10 (Appendix A) | [N2 amplitude source comparison](amplitude_sources/)  | [N2 with UMP2 amplitudes](amplitude_sources/example/n2_mp2.py)                             |

## Running an example

AFQMC calculations using `trot` are best performed on GPUs, as the code is not optimized for CPU execution. Larger calculations have a staging step to prepare the trial wave function and Hamiltonian performed on the CPU using PySCF, after which the AFQMC is performed separately on the GPU.

# Data for *Scaling up auxiliary field quantum Monte Carlo based on coupled cluster trial wave functions*

Numerical data and example calculations for the AFQMC pair-sampling paper. Each directory contains the data for a manuscript section and one representative calculation with archived output. The examples use the public Trotter API on `main`, checked at [d6a48d7](https://github.com/ankit76/trot/tree/d6a48d79c06ec7845636887d733ef5a0e26d656a).

| Paper | Data | Example calculation |
| --- | --- | --- |
| Fig. 1 | [Alkane eigenmode ranks](alkanes/) | [Ethane RCCSD doubles spectrum](alkanes/example/ethane.py) |
| Fig. 3 | [Cholesky contributions](benzene/) | [Benzene CISD pair-sampler calibration](benzene/example/benzene.py) |
| Fig. 4 | [Size extensivity](size_extensivity/) | [Two separated H₂ molecules](size_extensivity/example/h2.py) |
| Figs. 5–6 | [System-size and basis-set scaling](scaling/) | [Restricted ethylene dimer](scaling/example/ethylene_dimer.py) |
| Fig. 7 and Table 2 | [Eigenmode compression](compression/) | [N₂ at 2.118 bohr](compression/example/n2.py) |
| Fig. 8 and Table 3 | [W4-17 total, atomization and reaction energies](w4/) | [Water in cc-pVTZ](w4/example/water.py) |
| Fig. 9 and Table 4 | [C₆₀ isomer geometries and energies](c60/) | [FNO trial preparation](c60/example/prepare.py) and [four-GPU AFQMC](c60/example/afqmc.py) |
| Fig. 10 (Appendix A) | [N₂ amplitude-source comparison](amplitude_sources/) | [N₂ with UMP2 amplitudes](amplitude_sources/example/n2_mp2.py) |

Fig. 2 illustrates tensor contractions. Table 1 defines the paper’s notation.

## Running an example

The Python inputs specify their geometries, frozen cores, trial amplitudes and sampling settings. The AFQMC inputs use restricted walkers. With PySCF and Trotter installed, run an input from its example directory. For instance, the following runs the full two-molecule size-extensivity example and saves its log.

```sh
cd size_extensivity/example
python -u h2.py | tee run.log
```

The input prints the PySCF output and running AFQMC estimates. To save raw blocks for later analysis, pass `sample_dir="samples"` to `af.kernel()`. The C₆₀ example has separate CPU preparation and GPU measurement steps. See the [Trotter installation instructions](https://github.com/ankit76/trot/tree/d6a48d79c06ec7845636887d733ef5a0e26d656a#readme) for CPU and GPU environments.

The bundled output files contain excerpts or result records from the original PySCF and AFQMC calculations. The rewritten inputs express the same scientific cases with the current API. Sampler tuning and numerical details can change with the code revision and hardware. Use the archived data for the paper’s points, statistical errors and timings.

Absolute energies are in hartree. Energy differences labeled kcal/mol use 627.5094740631 kcal/mol per hartree unless specified in the section data. Columns labeled `stderr` or `se` give one statistical standard error.

# Sharp depth-constrained partial charging under a variance budget

Chain.Ren · Independent research · 2026-11-27

For closed qubit batteries starting empty, this calculates the fastest approximate charge at bounded trajectory entanglement depth, for either a target squared fidelity or a target mean excitation. The resource is the standard deviation of a time-independent charging Hamiltonian; no ancilla or time-dependent controls are used. For the mean-excitation target, an undersized remainder block stays idle until an explicit charge threshold.

[Complete theorem and proof](PROOF.md) · [Verification script](verify.py) · [Release](https://github.com/Asakitan/partial-quantum-battery-depth-frontiers/releases/tag/proof-v1.0.1) · [Citation](CITATION.cff) · [Prior results](SOURCES.md)

Run `python -B verify.py` (Python 3.10+, standard library) for exact finite checks.

# Probe trace

Each box shows the slot visited at the probe number above it. The key starts at home $0$. Slot $3$ is the sole vacancy. [The definitions](../../QuadraticProbing/Defs.lean) count the first probe as attempt one and start the scan at the home after $n$ failures.

![Probe sequences for squares and triangular offsets](probes.svg)

From the repository root, check the diagram against the sequences computed by [probes.py](probes.py).

```sh
python3 docs/figures/probes.py | diff -u docs/figures/probes.svg -
```

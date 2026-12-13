# WP1 deviations from the pre-registration

## D1: dephased control was implemented incorrectly in the first noisy run (P2)

**Pre-registered definition:** `dephased` = equal mixture of the coherent
circuit with and without a Z on Q after step 1, meaning full dephasing of the
branch. The return test applies "the inverse of every unitary in the circuit".
For a dephasing channel, that means the controller does **not** undo the
unknown random Z. The ideal prediction was return = 0.50.

**What v1 of `scripts/wp1_benchmark.py` did:**

```python
base = protocol(V, ProtocolOptions())
if z:
    base = base[:3] + [op("z", 0)] + base[3:]
out.append((0.5, base, base + inverse(base)))   # inverse(base) also undoes the Z
```

Because `inverse(base)` includes Z†, the return circuit removed the twirl, and
the "dephased" control was coherent with respect to the return test. Its noisy
return then matched the coherent circuit (Brisbane 0.909 vs 0.911 for pair 00),
so **P2 failed as pre-registered**. That failure is kept in
`wp1_results.json` under `noisy.<backend>.preregistered_verdicts`.

**Root cause:** no noiseless implementation check of the hardware circuits
against the ideal predictions. That check (`implementation_check`) now exists.
With the v2 circuits it reproduces every pre-registered ideal value to
sampling precision.

**Correction (post hoc, disclosed):** the twirled circuit's return test now
appends the inverse of the *coherent* circuit. Only the dephased control was
re-run, with the same seeds, shots and test statistic. The result is stored
separately as `P2_corrected_post_hoc`. The P1, P3, P4 and P5 read-outs do not
use the dephased return circuit and are unaffected.

The corrected P2 is a post-hoc analysis and should be weighted as such. In a
real hardware campaign this would require a fresh pre-registered run.

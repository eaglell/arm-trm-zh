##### ​K1.1.8 Unallocated System register access
instructions

##### K1.1.8 Unallocated System register access instructions

From the introduction of the Armv8-A architecture, accesses to unallocated System register encodings are <span class="small">UNDEFINED</span>.

This includes:

- Reads using encodings that are defined as WO.

- Writes using encodings that are defined as RO.

- `MCR` or `MRC` accesses to using a set of {`coproc`, `CRn`, `opc1`, `CRm`, `opc2`} values that the Armv7 architecture defined as <span class="small">UNPREDICTABLE</span>.

- `MCRR` and `MRRC` instructions with unallocated values of `opc1` or `CRm` that are described as <span class="small">UNPREDICTABLE</span> are <span class="small">UNDEFINED</span> in the Armv8-A and later architectures.

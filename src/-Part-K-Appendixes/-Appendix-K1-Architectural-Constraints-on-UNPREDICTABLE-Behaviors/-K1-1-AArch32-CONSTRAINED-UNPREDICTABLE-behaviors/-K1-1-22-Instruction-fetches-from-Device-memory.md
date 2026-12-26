##### ​K1.1.22 Instruction fetches from Device
memory

##### K1.1.22 Instruction fetches from Device memory

Instruction fetches from Device memory are <span class="small">CONSTRAINED UNPREDICTABLE</span>.

If a location in memory has the Device attribute and is not marked as execute-never, then an implementation might perform speculative instruction accesses to this memory location when address translation is enabled.

If a branch causes the Program Counter to point to a location in memory with the Device attribute that is not marked as execute-never for the current Exception level for instruction fetches, then an implementation must perform one of the following behaviors:

- It treats the instruction fetch as if it were to a memory location with the Normal, Non-cacheable attribute.

- It generates a Permission fault.

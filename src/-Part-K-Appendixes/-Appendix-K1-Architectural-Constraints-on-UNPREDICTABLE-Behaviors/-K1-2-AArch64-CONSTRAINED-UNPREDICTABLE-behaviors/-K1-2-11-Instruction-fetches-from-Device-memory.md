##### ​K1.2.11 Instruction fetches from Device
memory

##### K1.2.11 Instruction fetches from Device memory

Instruction fetches from Device memory are <span class="small">CONSTRAINED UNPREDICTABLE</span>.

If a location in memory has the Device attribute and is not marked as execute-never, then an implementation might perform speculative instruction accesses to this memory location at times when address translation is enabled.

For an instruction fetch from a memory location with the Device attribute that is not marked as execute-never for the current Exception level, an implementation can either:

- Treat the instruction fetch as if it were to a memory location with the Normal, Non-cacheable attribute.

- Take a Permission fault.

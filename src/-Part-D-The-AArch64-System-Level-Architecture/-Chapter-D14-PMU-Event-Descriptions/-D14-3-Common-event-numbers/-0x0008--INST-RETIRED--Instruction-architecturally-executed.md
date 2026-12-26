##### ​0x0008, INST_RETIRED,
Instruction architecturally executed

##### `0x0008`, INST_RETIRED, Instruction architecturally executed

The counter counts each architecturally-executed instruction.

If FEAT_PMUv3p9 is implemented, then the counter counts architecturally-executed `MOVPRFX` instructions.

Otherwise, it is <span class="small">IMPLEMENTATION DEFINED</span> whether the counter counts architecturally-executed `MOVPRFX` instructions.

PMCEID0_EL0\[8\] reads as 1 if this event is implemented and 0 otherwise.

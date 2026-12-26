##### ​0x8009, ASE_UOP_SPEC,
Microarchitectural operation speculatively executed, Advanced
SIMD

##### `0x8009`, ASE_UOP_SPEC, Microarchitectural operation speculatively executed, Advanced SIMD

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> microarchitectural operation counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x800B--ASE-SVE-UOP-SPEC--Microarchitectural-operation-speculatively-executed--Advanced-SIMD-or-SVE?lang=en#event_ase_sve_uop_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x800B--ASE-SVE-UOP-SPEC--Microarchitectural-operation-speculatively-executed--Advanced-SIMD-or-SVE?lang=en#event_ase_sve_uop_spec">ASE_SVE_UOP_SPEC</a> due to an A64 Advanced SIMD instruction.

It is <span class="small">IMPLEMENTATION DEFINED</span> whether the counter counts microarchitectural operations due to Advanced SIMD scalar instructions.

It is <span class="small">IMPLEMENTATION DEFINED</span> which Advanced SIMD microarchitectural operations are counted in AArch32 state.

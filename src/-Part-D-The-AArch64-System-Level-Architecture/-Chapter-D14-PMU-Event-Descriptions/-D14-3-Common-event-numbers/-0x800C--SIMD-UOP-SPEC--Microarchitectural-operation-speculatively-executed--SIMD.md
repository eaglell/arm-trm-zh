##### ​0x800C, SIMD_UOP_SPEC,
Microarchitectural operation speculatively executed, SIMD

##### `0x800C`, SIMD_UOP_SPEC, Microarchitectural operation speculatively executed, SIMD

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> microarchitectural operation counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8008--UOP-SPEC--Microarchitectural-operation-speculatively-executed?lang=en#event_uop_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8008--UOP-SPEC--Microarchitectural-operation-speculatively-executed?lang=en#event_uop_spec">UOP_SPEC</a> due to any of:

- An SVE instruction other than non-SIMD SVE instructions.
- An A64 Advanced SIMD instruction other than an Advanced SIMD scalar instruction.

It is <span class="small">IMPLEMENTATION DEFINED</span> which Advanced SIMD microarchitectural operations are counted in AArch32 state.

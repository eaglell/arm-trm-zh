##### ​0x8086, ASE_SVE_ST_SPEC,
Operation speculatively executed, Advanced SIMD or SVE store

##### `0x8086`, ASE_SVE_ST_SPEC, Operation speculatively executed, Advanced SIMD or SVE store

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> operation that writes to memory counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8084--ASE-SVE-LDST-SPEC--Operation-speculatively-executed--Advanced-SIMD-or-SVE-load-or-store?lang=en#event_ase_sve_ldst_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8084--ASE-SVE-LDST-SPEC--Operation-speculatively-executed--Advanced-SIMD-or-SVE-load-or-store?lang=en#event_ase_sve_ldst_spec">ASE_SVE_LDST_SPEC</a> due to an A64 Advanced SIMD or SVE store instruction.

It is <span class="small">IMPLEMENTATION DEFINED</span> which Advanced SIMD store operations are counted in AArch32 state.

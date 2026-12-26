##### ​0x8021, ASE_FP_DIV_SPEC,
Floating-point operation speculatively executed, Advanced SIMD
divide

##### `0x8021`, ASE_FP_DIV_SPEC, Floating-point operation speculatively executed, Advanced SIMD divide

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> floating-point divide operation counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8023--ASE-SVE-FP-DIV-SPEC--Floating-point-operation-speculatively-executed--Advanced-SIMD-or-SVE-divide?lang=en#event_ase_sve_fp_div_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8023--ASE-SVE-FP-DIV-SPEC--Floating-point-operation-speculatively-executed--Advanced-SIMD-or-SVE-divide?lang=en#event_ase_sve_fp_div_spec">ASE_SVE_FP_DIV_SPEC</a> due to any of the following A64 instructions:

- Advanced SIMD: FDIV.

It is <span class="small">IMPLEMENTATION DEFINED</span> which floating-point divide operations are counted in AArch32 state.

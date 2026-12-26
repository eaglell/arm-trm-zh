##### ​0x8025, ASE_FP_SQRT_SPEC,
Floating-point operation speculatively executed, Advanced SIMD square
root

##### `0x8025`, ASE_FP_SQRT_SPEC, Floating-point operation speculatively executed, Advanced SIMD square root

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> floating-point square-root operation counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8027--ASE-SVE-FP-SQRT-SPEC--Floating-point-operation-speculatively-executed--Advanced-SIMD-or-SVE-square-root?lang=en#event_ase_sve_fp_sqrt_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8027--ASE-SVE-FP-SQRT-SPEC--Floating-point-operation-speculatively-executed--Advanced-SIMD-or-SVE-square-root?lang=en#event_ase_sve_fp_sqrt_spec">ASE_SVE_FP_SQRT_SPEC</a> due to any of the following A64 instructions:

- Advanced SIMD: FSQRT.

It is <span class="small">IMPLEMENTATION DEFINED</span> which floating-point square-root operations are counted in AArch32 state.

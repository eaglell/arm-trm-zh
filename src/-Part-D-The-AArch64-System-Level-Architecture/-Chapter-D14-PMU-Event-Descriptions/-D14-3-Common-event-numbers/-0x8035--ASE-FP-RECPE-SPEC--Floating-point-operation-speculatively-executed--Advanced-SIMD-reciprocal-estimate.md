##### ​0x8035, ASE_FP_RECPE_SPEC,
Floating-point operation speculatively executed, Advanced SIMD
reciprocal estimate

##### `0x8035`, ASE_FP_RECPE_SPEC, Floating-point operation speculatively executed, Advanced SIMD reciprocal estimate

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> floating-point reciprocal estimate operation counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8037--ASE-SVE-FP-RECPE-SPEC--Floating-point-operation-speculatively-executed--Advanced-SIMD-or-SVE-reciprocal-estimate?lang=en#event_ase_sve_fp_recpe_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8037--ASE-SVE-FP-RECPE-SPEC--Floating-point-operation-speculatively-executed--Advanced-SIMD-or-SVE-reciprocal-estimate?lang=en#event_ase_sve_fp_recpe_spec">ASE_SVE_FP_RECPE_SPEC</a> due to any of the following A64 instructions:

- Advanced SIMD: FRECPE or FRSQRTE.

It is <span class="small">IMPLEMENTATION DEFINED</span> which floating-point reciprocal estimate operations are counted in AArch32 state.

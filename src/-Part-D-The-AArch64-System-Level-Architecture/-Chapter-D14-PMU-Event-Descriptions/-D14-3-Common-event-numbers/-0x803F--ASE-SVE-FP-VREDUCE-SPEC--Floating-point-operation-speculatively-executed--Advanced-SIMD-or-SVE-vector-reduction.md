##### ​0x803F,
ASE_SVE_FP_VREDUCE_SPEC, Floating-point operation speculatively
executed, Advanced SIMD or SVE vector reduction

##### `0x803F`, ASE_SVE_FP_VREDUCE_SPEC, Floating-point operation speculatively executed, Advanced SIMD or SVE vector reduction

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> floating-point reduction operation counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8013--ASE-SVE-FP-SPEC--Floating-point-operation-speculatively-executed--Advanced-SIMD-or-SVE?lang=en#event_ase_sve_fp_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8013--ASE-SVE-FP-SPEC--Floating-point-operation-speculatively-executed--Advanced-SIMD-or-SVE?lang=en#event_ase_sve_fp_spec">ASE_SVE_FP_SPEC</a> due to any of the following A64 instructions:

- Advanced SIMD: FADDP, FMAXNMP, FMAXNMV, FMAXP, FMAXV, FMINNMP, FMINNMV, FMINP, or FMINV.
- SVE: FADDV, FMAXNMV, FMAXV, FMINNMV, or FMINV.
- SVE2: FADDP, FADDQV, FMAXNMP, FMAXNMQV, FMAXP, FMAXQV, FMINNMP, FMINNMQV, FMINP, or FMINQV.

It is <span class="small">IMPLEMENTATION DEFINED</span> which floating-point reduction operations are counted in AArch32 state.

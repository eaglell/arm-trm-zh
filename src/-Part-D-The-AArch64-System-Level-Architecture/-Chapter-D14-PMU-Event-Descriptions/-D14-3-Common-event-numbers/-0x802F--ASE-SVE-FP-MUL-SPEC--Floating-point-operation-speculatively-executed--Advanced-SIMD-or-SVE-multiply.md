##### ​0x802F,
ASE_SVE_FP_MUL_SPEC, Floating-point operation speculatively executed,
Advanced SIMD or SVE multiply

##### `0x802F`, ASE_SVE_FP_MUL_SPEC, Floating-point operation speculatively executed, Advanced SIMD or SVE multiply

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> floating-point fused multiply-add or multiply-subtract operation counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x802C--FP-MUL-SPEC--Floating-point-operation-speculatively-executed--multiply?lang=en#event_fp_mul_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x802C--FP-MUL-SPEC--Floating-point-operation-speculatively-executed--multiply?lang=en#event_fp_mul_spec">FP_MUL_SPEC</a> due to any of the following A64 instructions:

- Advanced SIMD: FMUL or FMULX.
- SVE: FMUL, FMULX, or FTSMUL.
- SVE2: BFMUL.

It is <span class="small">IMPLEMENTATION DEFINED</span> which floating-point fused multiply-add or multiply-subtract operations are counted in AArch32 state.

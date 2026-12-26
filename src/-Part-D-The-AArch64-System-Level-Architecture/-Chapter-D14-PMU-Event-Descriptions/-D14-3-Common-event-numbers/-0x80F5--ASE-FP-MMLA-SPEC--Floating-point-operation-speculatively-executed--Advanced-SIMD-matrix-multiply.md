##### ​0x80F5, ASE_FP_MMLA_SPEC,
Floating-point operation speculatively executed, Advanced SIMD matrix
multiply

##### `0x80F5`, ASE_FP_MMLA_SPEC, Floating-point operation speculatively executed, Advanced SIMD matrix multiply

The counter counts each floating-point matrix multiply operation counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x80F7--ASE-SVE-FP-MMLA-SPEC--Floating-point-operation-speculatively-executed--Advanced-SIMD-or-SVE-matrix-multiply?lang=en#event_ase_sve_fp_mmla_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x80F7--ASE-SVE-FP-MMLA-SPEC--Floating-point-operation-speculatively-executed--Advanced-SIMD-or-SVE-matrix-multiply?lang=en#event_ase_sve_fp_mmla_spec">ASE_SVE_FP_MMLA_SPEC</a> due to any of the following A64 instructions:

- When FEAT_BF16 is implemented, Advanced SIMD: BFMMLA.
- When FEAT_F8F16MM is implemented, Advanced SIMD: FMMLA (8-bit floating-point to half-precision) or FMMLA (8-bit floating-point to single-precision).

It is <span class="small">IMPLEMENTATION DEFINED</span> which floating-point matrix multiply operations are counted in AArch32 state.

##### ​0x80F3,
ASE_SVE_FP_DOT_SPEC, Floating-point operation speculatively executed,
Advanced SIMD or SVE dot-product

##### `0x80F3`, ASE_SVE_FP_DOT_SPEC, Floating-point operation speculatively executed, Advanced SIMD or SVE dot-product

The counter counts each dot-product operation counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8010--FP-SPEC--Floating-point-operation-speculatively-executed--including-SIMD?lang=en#event_fp_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8010--FP-SPEC--Floating-point-operation-speculatively-executed--including-SIMD?lang=en#event_fp_spec">FP_SPEC</a> due to any of the following A64 instructions:

- When FEAT_BF16 is implemented, Advanced SIMD: BFDOT.
- When FEAT_FP8DOT2 is implemented, Advanced SIMD: FDOT (2-way, by element) or FDOT (2-way, vector).
- When FEAT_FP8DOT4 is implemented, Advanced SIMD: FDOT (4-way, by element) or FDOT (4-way, vector).
- SVE: BFDOT.
- SVE2: FDOT.

It is <span class="small">IMPLEMENTATION DEFINED</span> which dot-product operations are counted in AArch32 state.

##### ​0x80F9, ASE_INT_DOT_SPEC,
Operation speculatively executed, Advanced SIMD integer
dot-product

##### `0x80F9`, ASE_INT_DOT_SPEC, Operation speculatively executed, Advanced SIMD integer dot-product

The counter counts each integer dot product operation counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x80FB--ASE-SVE-INT-DOT-SPEC--Integer-operation-speculatively-executed--Advanced-SIMD-or-SVE-dot-product?lang=en#event_ase_sve_int_dot_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x80FB--ASE-SVE-INT-DOT-SPEC--Integer-operation-speculatively-executed--Advanced-SIMD-or-SVE-dot-product?lang=en#event_ase_sve_int_dot_spec">ASE_SVE_INT_DOT_SPEC</a> due to any of the following A64 instructions:

- When FEAT_DotProd is implemented, Advanced SIMD: SDOT or UDOT.
- When FEAT_I8MM is implemented, Advanced SIMD: SUDOT (by element) or USDOT.

It is <span class="small">IMPLEMENTATION DEFINED</span> which integer dot product operations are counted in AArch32 state.

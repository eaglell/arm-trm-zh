##### ​0x80B5,
ASE_SVE_UNALIGNED_LD_SPEC, Advanced SIMD or SVE unaligned read

##### `0x80B5`, ASE_SVE_UNALIGNED_LD_SPEC, Advanced SIMD or SVE unaligned read

The counter counts each unaligned memory access counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x80B4--ASE-SVE-UNALIGNED-LDST-SPEC--Advanced-SIMD-or-SVE-unaligned-access?lang=en#event_ase_sve_unaligned_ldst_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x80B4--ASE-SVE-UNALIGNED-LDST-SPEC--Advanced-SIMD-or-SVE-unaligned-access?lang=en#event_ase_sve_unaligned_ldst_spec">ASE_SVE_UNALIGNED_LDST_SPEC</a> due to an A64 Advanced SIMD or SVE load instruction.

The unaligned access is counted even if it is subsequently converted into multiple aligned accesses.

It is <span class="small">IMPLEMENTATION DEFINED</span> which unaligned Advanced SIMD load operations are counted in AArch32 state.

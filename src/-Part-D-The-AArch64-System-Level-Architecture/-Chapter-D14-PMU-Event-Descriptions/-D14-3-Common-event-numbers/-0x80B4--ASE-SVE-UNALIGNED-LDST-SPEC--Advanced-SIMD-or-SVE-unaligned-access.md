##### ​0x80B4,
ASE_SVE_UNALIGNED_LDST_SPEC, Advanced SIMD or SVE unaligned
access

##### `0x80B4`, ASE_SVE_UNALIGNED_LDST_SPEC, Advanced SIMD or SVE unaligned access

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> A64 Advanced SIMD or SVE load or store instruction where either:

- A contiguous vector address is not aligned to the minimum of the in-memory size of the vector and the cache line size, in bytes.
- A gather, scatter, or single element address is not aligned to the memory element access size, in bytes.

The unaligned access is counted even if it is subsequently converted into multiple aligned accesses.

It is <span class="small">IMPLEMENTATION DEFINED</span> which unaligned Advanced SIMD load or store operations are counted in AArch32 state.

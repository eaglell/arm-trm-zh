##### ​0x8004, SIMD_INST_SPEC,
Operation speculatively executed, SIMD

##### `0x8004`, SIMD_INST_SPEC, Operation speculatively executed, SIMD

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> operation due to any of:

- An Advanced SIMD data-processing operation. Advanced SIMD scalar data-processing operations are not counted.
- An SVE SIMD data-processing operation. SVE non-SIMD data-processing operations are not counted.
- An SME SIMD data-processing operation. SME non-SIMD data-processing operations are not counted.
- A structure load/store of one or more SIMD&FP registers.
- A load and replicate to one or more SIMD&FP registers.
- A scalar load/store of a SIMD&FP Q register or pair of Q registers.
- An SVE or SME load/store.

It is <span class="small">IMPLEMENTATION DEFINED</span> which Advanced SIMD operations are counted in AArch32 state.

When Armv9.5 is not implemented, it is <span class="small">IMPLEMENTATION DEFINED</span> whether scalar loads and stores to SIMD&FP registers other than those listed above are counted.

When Armv9.5 is implemented, other scalar loads and stores to SIMD&FP registers are not counted.

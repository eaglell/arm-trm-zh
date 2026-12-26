##### ​0x8038, FP_CVT_SPEC,
Floating-point operation speculatively executed, convert

##### `0x8038`, FP_CVT_SPEC, Floating-point operation speculatively executed, convert

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> floating-point convert operation due to any of:

- An A64 scalar floating-point conversion instruction.
- An Advanced SIMD floating-point conversion instruction.
- An SVE register targeting floating-point conversion instruction.

This includes both conversions between floating-point types, and conversions between integer and floating-point types.

It is <span class="small">IMPLEMENTATION DEFINED</span> which floating-point convert operations are counted in AArch32 state.

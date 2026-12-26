##### ​0x805E,
SVE_INT_VREDUCE_SPEC, Integer operation speculatively executed, SVE
reduction

##### `0x805E`, SVE_INT_VREDUCE_SPEC, Integer operation speculatively executed, SVE reduction

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> across-vector and pairwise integer reduction operation counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x805F--ASE-SVE-INT-VREDUCE-SPEC--Integer-operation-speculatively-executed--Advanced-SIMD-or-SVE-reduction?lang=en#event_ase_sve_int_vreduce_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x805F--ASE-SVE-INT-VREDUCE-SPEC--Integer-operation-speculatively-executed--Advanced-SIMD-or-SVE-reduction?lang=en#event_ase_sve_int_vreduce_spec">ASE_SVE_INT_VREDUCE_SPEC</a> due to any of the following instructions:

- SVE: ANDV, EORV, ORV, SADDV, SMAXV, SMINV, UADDV, UMAXV, or UMINV.
- SVE2: ADDP, ADDQV, ANDQV, EORQV, ORQV, SADALP, SMAXP, SMAXQV, SMINP, SMINQV, UADALP, UMAXP, UMAXQV, UMINP, or UMINQV.

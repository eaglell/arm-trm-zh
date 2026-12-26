##### ​0x804F,
SVE_INT_MULH64_SPEC, Integer operation speculatively executed, SVE 64×64
multiply high part

##### `0x804F`, SVE_INT_MULH64_SPEC, Integer operation speculatively executed, SVE 64×64 multiply high part

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> 64×64 integer multiply returning high part operation counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x804E--INT-MULH64-SPEC--Integer-operation-speculatively-executed--64-64-multiply-returning-high-part?lang=en#event_int_mulh64_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x804E--INT-MULH64-SPEC--Integer-operation-speculatively-executed--64-64-multiply-returning-high-part?lang=en#event_int_mulh64_spec">INT_MULH64_SPEC</a> due to any of the following instructions:

- SVE: SMULH (predicated) or UMULH (predicated).
- SVE2: SMULH (unpredicated), SQDMULH, SQRDMULH, or UMULH (unpredicated).

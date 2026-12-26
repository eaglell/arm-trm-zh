##### ​0x8078, SVE_UNPRED_SPEC,
Operation speculatively executed, SVE unpredicated

##### `0x8078`, SVE_UNPRED_SPEC, Operation speculatively executed, SVE unpredicated

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> SIMD operation due to any of:

- An SVE instruction without a Governing predicate operand.
- An SME instruction without any Governing predicate operands.

If FEAT_SME is implemented, operations due to SVE and SME instructions with at least one Governing predicate operand that determines the Active elements are not counted.

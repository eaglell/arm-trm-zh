##### ​0x80CC, LD_SCALE_OPS_SPEC,
Scalable load element operations speculatively executed

##### `0x80CC`, LD_SCALE_OPS_SPEC, Scalable load element operations speculatively executed

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#caceiega" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#caceiega">Memory-read operation</a> counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x80CA--LDST-SCALE-OPS-SPEC--Scalable-load-or-store-element-operations-speculatively-executed?lang=en#event_ldst_scale_ops_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x80CA--LDST-SCALE-OPS-SPEC--Scalable-load-or-store-element-operations-speculatively-executed?lang=en#event_ldst_scale_ops_spec">LDST_SCALE_OPS_SPEC</a> due to any of:

- An SVE vector load instruction other than a replicating `LD1R`, `LD1RQ`, or `LD1RO` instruction.
- An SME vector load instruction.

See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cachgccd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cachgccd">SIMD SVE and SME instructions</a> for information on the counter increment for different types of instruction.

The counter does not count tag loads.

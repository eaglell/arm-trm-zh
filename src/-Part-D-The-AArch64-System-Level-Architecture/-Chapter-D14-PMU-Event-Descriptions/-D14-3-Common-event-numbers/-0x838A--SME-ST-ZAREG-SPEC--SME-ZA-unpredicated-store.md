##### ​0x838A, SME_ST_ZAREG_SPEC,
SME ZA unpredicated store

##### `0x838A`, SME_ST_ZAREG_SPEC, SME ZA unpredicated store

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> operation that writes to memory counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8388--SME-LDST-ZAREG-SPEC--SME-ZA-unpredicated-load-store?lang=en#event_sme_ldst_zareg_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8388--SME-LDST-ZAREG-SPEC--SME-ZA-unpredicated-load-store?lang=en#event_sme_ldst_zareg_spec">SME_LDST_ZAREG_SPEC</a> that was due to an unpredicated instruction targeting the ZA array.

That is, due to any of the following instructions:

- SME2: STR (array vector).

##### ​0x838E, SME_ST_ZTREG_SPEC,
SME ZT unpredicated store

##### `0x838E`, SME_ST_ZTREG_SPEC, SME ZT unpredicated store

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> operation that writes to memory counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x838C--SME-LDST-ZTREG-SPEC--SME-ZT-unpredicated-load-store?lang=en#event_sme_ldst_ztreg_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x838C--SME-LDST-ZTREG-SPEC--SME-ZT-unpredicated-load-store?lang=en#event_sme_ldst_ztreg_spec">SME_LDST_ZTREG_SPEC</a> that was due to an unpredicated instruction targeting the ZT register.

That is, due to any of the following instructions:

- SME2: STR (table).

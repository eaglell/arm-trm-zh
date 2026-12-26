##### ​0x8364, SME_INT16_SPEC,
Operation speculatively executed, SME 16-bit integer,
data-processing

##### `0x8364`, SME_INT16_SPEC, Operation speculatively executed, SME 16-bit integer, data-processing

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> 16-bit integer data-processing operation counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8378--SME-INT-SPEC--Operation-speculatively-executed--SME-integer--data-processing?lang=en#event_sme_int_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8378--SME-INT-SPEC--Operation-speculatively-executed--SME-integer--data-processing?lang=en#event_sme_int_spec">SME_INT_SPEC</a> due to an instruction which reads from or writes to any part of the ZA array.

This event counts based on the largest type read or written by an operation.

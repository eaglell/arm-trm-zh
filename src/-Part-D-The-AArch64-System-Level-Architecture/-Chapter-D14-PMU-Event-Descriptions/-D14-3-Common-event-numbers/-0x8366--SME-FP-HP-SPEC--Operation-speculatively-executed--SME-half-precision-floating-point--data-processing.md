##### ​0x8366, SME_FP_HP_SPEC,
Operation speculatively executed, SME half-precision floating-point,
data-processing

##### `0x8366`, SME_FP_HP_SPEC, Operation speculatively executed, SME half-precision floating-point, data-processing

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> half-precision floating-point data-processing operation counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8352--SME-FP-SPEC--Operation-speculatively-executed--SME-floating-point--data-processing?lang=en#event_sme_fp_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8352--SME-FP-SPEC--Operation-speculatively-executed--SME-floating-point--data-processing?lang=en#event_sme_fp_spec">SME_FP_SPEC</a> due to an instruction which reads from or writes to any part of the ZA array.

This event counts based on the largest type read or written by an operation.

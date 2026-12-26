##### ​0x835E, SME_INST_SPEC,
Operation speculatively executed, SME

##### `0x835E`, SME_INST_SPEC, Operation speculatively executed, SME

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> operation counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x835F--SE-INST-SPEC--Operation-speculatively-executed--Advanced-SIMD--SVE--or-SME?lang=en#event_se_inst_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x835F--SE-INST-SPEC--Operation-speculatively-executed--Advanced-SIMD--SVE--or-SME?lang=en#event_se_inst_spec">SE_INST_SPEC</a> that is classified as an SME operation.

An SME operation is any operation due to an instruction that operates on the ZA or ZT registers that is not any of the following:

- A non-SIMD SME operation.

Operations due to instructions defined by FEAT_SME which involve the SVE registers but do not involve any ZA or ZT registers are counted as SVE operations.

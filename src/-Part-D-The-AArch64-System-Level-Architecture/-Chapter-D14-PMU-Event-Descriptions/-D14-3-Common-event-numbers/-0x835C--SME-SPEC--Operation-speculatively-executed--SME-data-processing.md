##### ​0x835C, SME_SPEC, Operation
speculatively executed, SME data processing

##### `0x835C`, SME_SPEC, Operation speculatively executed, SME data processing

The counter counts each operation counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x835D--SE-SPEC--Operation-speculatively-executed--Advanced-SIMD--SVE--or-SME-data-processing?lang=en#event_se_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x835D--SE-SPEC--Operation-speculatively-executed--Advanced-SIMD--SVE--or-SME-data-processing?lang=en#event_se_spec">SE_SPEC</a> that is an SME data-processing operation.

An SME data-processing operation is any operation due to an instruction that operates on the ZA or ZT registers that is not any of the following:

- A load or store operation. These are counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x835E--SME-INST-SPEC--Operation-speculatively-executed--SME?lang=en#event_sme_inst_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x835E--SME-INST-SPEC--Operation-speculatively-executed--SME?lang=en#event_sme_inst_spec">SME_INST_SPEC</a>.
- A non-SIMD SME operation.

Operations due to data-processing instructions defined by FEAT_SME which involve the SVE registers but do not involve any ZA or ZT registers are counted as SVE data-processing operations.

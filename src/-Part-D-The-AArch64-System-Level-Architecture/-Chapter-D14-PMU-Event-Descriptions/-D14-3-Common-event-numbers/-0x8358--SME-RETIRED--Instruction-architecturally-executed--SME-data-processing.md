##### ​0x8358, SME_RETIRED, Instruction
architecturally executed, SME data processing

##### `0x8358`, SME_RETIRED, Instruction architecturally executed, SME data processing

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacciiig" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacciiig">architecturally executed</a> instruction counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8359--SE-RETIRED--Instruction-architecturally-executed--Advanced-SIMD--SVE--or-SME-data-processing?lang=en#event_se_retired" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8359--SE-RETIRED--Instruction-architecturally-executed--Advanced-SIMD--SVE--or-SME-data-processing?lang=en#event_se_retired">SE_RETIRED</a> that is classified as an SME data-processing instruction.

An SME data-processing instruction is any instruction that operates on the ZA or ZT registers that is not any of the following:

- A load or store instruction. These are counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x835A--SME-INST-RETIRED--Instruction-architecturally-executed--SME?lang=en#event_sme_inst_retired" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x835A--SME-INST-RETIRED--Instruction-architecturally-executed--SME?lang=en#event_sme_inst_retired">SME_INST_RETIRED</a>.
- A non-SIMD SME instruction.

Data-processing instructions defined by FEAT_SME which involve the SVE registers but do not involve any ZA or ZT registers are counted as SVE data-processing instructions.

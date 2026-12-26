### ​Chapter C5 The A64 System Instruction
Class

### Chapter C5 The A64 System Instruction Class

This chapter describes the A64 System instruction class, and the System instruction class encoding space, that is a subset of the System registers encoding space. It contains the following sections:

<div>

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space?lang=en#babcdjge" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space?lang=en#babcdjge">The System instruction class encoding space</a>

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers?lang=en#aarch64_operations_special_purpose_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers?lang=en#aarch64_operations_special_purpose_registers">Special-purpose registers</a>

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance?lang=en#aarch64_operations_cache_maintenance" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance?lang=en#aarch64_operations_cache_maintenance">A64 System instructions for cache maintenance</a>

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation?lang=en#aarch64_operations_address_translation" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-4-A64-System-instructions-for-address-translation?lang=en#aarch64_operations_address_translation">A64 System instructions for address translation</a>

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-5-A64-System-instructions-for-TLB-maintenance?lang=en#aarch64_operations_tlb_maintenance" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-5-A64-System-instructions-for-TLB-maintenance?lang=en#aarch64_operations_tlb_maintenance">A64 System instructions for TLB maintenance</a>

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-6-A64-System-instructions-for-prediction-restriction?lang=en#aarch64_operations_prediction_restriction" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-6-A64-System-instructions-for-prediction-restriction?lang=en#aarch64_operations_prediction_restriction">A64 System instructions for prediction restriction</a>

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-7-A64-System-instructions-for-the-Branch-Record-Buffer-Extension?lang=en#aarch64_operations_branch_record_buffer" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-7-A64-System-instructions-for-the-Branch-Record-Buffer-Extension?lang=en#aarch64_operations_branch_record_buffer">A64 System instructions for the Branch Record Buffer Extension</a>

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-8-A64-System-instructions-for-the-Trace-Extension?lang=en#aarch64_operations_trace_extension" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-8-A64-System-instructions-for-the-Trace-Extension?lang=en#aarch64_operations_trace_extension">A64 System instructions for the Trace Extension</a>

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-9-A64-System-instructions-for-the-Guarded-Control-Stack?lang=en#aarch64_operations_gcs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-9-A64-System-instructions-for-the-Guarded-Control-Stack?lang=en#aarch64_operations_gcs">A64 System instructions for the Guarded Control Stack</a>

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-10-A64-System-instructions-introduced-by-FEAT-RME-GPC3?lang=en#aarch64_operations_gpc3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-10-A64-System-instructions-introduced-by-FEAT-RME-GPC3?lang=en#aarch64_operations_gpc3">A64 System instructions introduced by FEAT_RME_GPC3</a>

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-11-A64-IMPLEMENTATION-DEFINED-System-instructions?lang=en#aarch64_operations_imp_def" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-11-A64-IMPLEMENTATION-DEFINED-System-instructions?lang=en#aarch64_operations_imp_def">A64 <span class="small">IMPLEMENTATION DEFINED</span> System instructions</a>

</div>

See <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C2-About-the-A64-Instruction-Descriptions/-C2-2-General-information-about-the-A64-instruction-descriptions?lang=en#babhhffa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C2-About-the-A64-Instruction-Descriptions/-C2-2-General-information-about-the-A64-instruction-descriptions?lang=en#babhhffa">General information about the A64 instruction descriptions</a> for information about entries used in the instruction encoding descriptions.

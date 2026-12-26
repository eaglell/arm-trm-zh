##### ​D17.6.3 Additional information for each
profiled branch or exception return

##### D17.6.3 Additional information for each profiled branch or exception return

For an <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#cbaecdig" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#cbaecdig">Architecturally executed</a> sampled branch or exception return operation, the profiling operation records:

- The sampled operation type as an unconditional branch or a conditional branch. Sampled exception returns are treated as unconditional branches by the Statistical Profiling Extension.

- If the branch is taken, the target virtual address of the branch. The target virtual address includes the Exception level and Security state of the target. If the sampled operation is an illegal exception return, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether the context information recorded in the target virtual address is the actual target context, or the target context that is described by the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-128-SPSR--Saved-Program-Status-Register?lang=en#reg_aarch32_spsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-128-SPSR--Saved-Program-Status-Register?lang=en#reg_aarch32_spsr">SPSR</a>.

- If the PE implements branch prediction, whether the branch was correctly predicted or mispredicted.

- Whether the branch was taken or not taken.

- Whether the branch was direct or indirect.

- If the branch is not taken, a target virtual address might be recorded. Software must treat this value if present as <span class="small">UNKNOWN</span>.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_spe_pbt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_spe_pbt">FEAT_SPE_PBT</a> is implemented, the target address of the most recently executed branch that was taken and retired in program order before the sampled operation.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_spe_crr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_spe_crr">FEAT_SPE_CRR</a> is implemented, whether the branch was a branch with link, a procedure return, or neither of these.

If an operation executes both a Branch and a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_gcs_data_access" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_gcs_data_access">Guarded Control Stack data access</a>, then all of the following apply:

- The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet">Operation Type packet</a> for the operation is Branch.

- The information for both the branch and the load or store is collected.

- The operation is treated as both a branch and a load or store for the purposes of filtering. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-5-Filtering-sample-records/-D17-5-1-Filtering-by-operation-type?lang=en#filtering_by_operation_type" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-5-Filtering-sample-records/-D17-5-1-Filtering-by-operation-type?lang=en#filtering_by_operation_type">Filtering sample records</a>.

A sampled operation that generates an exception is not treated as a branch.

It is <span class="small">IMPLEMENTATION DEFINED</span> whether an ISB instruction is treated as a branch to the next instruction.

###### D17.6.3.1 Previous branch target

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_spe_pbt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_spe_pbt">FEAT_SPE_PBT</a> adds the capability to record a packet for each event that provides the target address of the previous taken branch. <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-14-PMSIDR-EL1--Sampling-Profiling-ID-Register?lang=en#reg_aarch64_pmsidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-14-PMSIDR-EL1--Sampling-Profiling-ID-Register?lang=en#reg_aarch64_pmsidr_el1">PMSIDR_EL1</a>.PBT describes whether this feature is implemented.

When implemented, the profiling operation records the target address of the most recent branch that was taken and retired in program order before the sampled operation.

It is <span class="small">IMPLEMENTATION DEFINED</span> whether or not the profiling operation records the target address of the most recently taken branch instruction in the following cases:

- The sampled operation is not a sampled retired taken branch operation.

- The most recently taken branch instruction was a Context synchronization operation, exception-generating instruction, or exception return.

- No branch instruction has been retired, prior to the sampled operation, since the most recent Context synchronization operation or taken exception.

- No branch instruction has been retired recently, prior to the sampled operation. The definition of *recently* is <span class="small">IMPLEMENTATION SPECIFIC</span>, but should be such that this does not apply for most compiled code.

The profiling operation does not record the target address of the most recently taken branch instruction in the following cases:

- The most recently taken branch instruction was executed when profiling was disabled or prohibited.

- Either the most recently taken branch instruction or the sampled operation is still speculative.

##### ​A2.3.6 Armv9.5 架构
扩展

##### A2.3.6 Armv9.5 架构扩展

Armv9.5 架构扩展是 Armv9.4 的扩展。它增加了强制的和可选的架构特性。某些特性必须一同实现。若满足以下所有条件，则该实现符合 Armv9.5：

- 它符合 Armv9.4。

- 它包含 Armv9.5 中所有强制性的架构特性。

符合 Armv9.5 的实现还可以额外包含任何在 Armv9.5 中被定义为可选的特性。

所实现的特性必须满足要求某些特性一同实现的约束条件，如各特性描述中所规定。

###### FEAT_ASID2，支持并发使用两个 ASID

FEAT_ASID2 引入了为每个 TTBR_ELx 使用一个 ASID 的支持。

该特性仅在 AArch64 状态下受支持。

FEAT_ASID2 自 Armv9.3 起为 <span class="small">OPTIONAL</span>。

FEAT_ASID2 自 Armv9.5 起为强制。

如果实现了 FEAT_ASID2，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_tcr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_tcr2">FEAT_TCR2</a>。

以下字段标识 FEAT_ASID2 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-93-ID-AA64MMFR4-EL1--AArch64-Memory-Model-Feature-Register-4?lang=en#reg_aarch64_id_aa64mmfr4_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-93-ID-AA64MMFR4-EL1--AArch64-Memory-Model-Feature-Register-4?lang=en#reg_aarch64_id_aa64mmfr4_el1">ID_AA64MMFR4_EL1</a>.ASID2.

更多信息请参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-16-Translation-Lookaside-Buffers/-D8-16-3-Use-of-ASIDs-and-VMIDs-to-reduce-TLB-maintenance-requirements?lang=en#mdsec_use_of_asids_and_vmids_to_reduce_tlb_maintenance_requirements" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-16-Translation-Lookaside-Buffers/-D8-16-3-Use-of-ASIDs-and-VMIDs-to-reduce-TLB-maintenance-requirements?lang=en#mdsec_use_of_asids_and_vmids_to_reduce_tlb_maintenance_requirements">使用 ASID 和 VMID 减少 TLB 维护需求</a>。

###### FEAT_BWE2，断点和观察点增强 2

FEAT_BWE2 提供如下能力：当软件访问一个或多个用户提供的地址区域之外的地址时，生成观察点异常（Watchpoint exception）或调试事件。

该特性在 AArch64 和 AArch32 两种状态下均受支持。

FEAT_BWE2 自 Armv9.4 起为 <span class="small">OPTIONAL</span>。

在 Armv9.5 实现中，如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_bwe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_bwe">FEAT_BWE</a>，则实现了 FEAT_BWE2。

如果实现了 FEAT_BWE2，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_bwe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_bwe">FEAT_BWE</a>。

以下字段标识 FEAT_BWE2 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-83-ID-AA64DFR2-EL1--AArch64-Debug-Feature-Register-2?lang=en#reg_aarch64_id_aa64dfr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-83-ID-AA64DFR2-EL1--AArch64-Debug-Feature-Register-2?lang=en#reg_aarch64_id_aa64dfr2_el1">ID_AA64DFR2_EL1</a>.BWE.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-26-EDDFR2--External-Debug-Feature-Register-2?lang=en#reg_ext_eddfr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-26-EDDFR2--External-Debug-Feature-Register-2?lang=en#reg_ext_eddfr2">EDDFR2</a>.BWE.

更多信息请参见：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-9-Watchpoint-exceptions/-D2-9-1-About-Watchpoint-exceptions?lang=en#bcgjjijb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-9-Watchpoint-exceptions/-D2-9-1-About-Watchpoint-exceptions?lang=en#bcgjjijb">关于观察点异常</a>。

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-9-Watchpoint-exceptions/-D2-9-8-Exception-syndrome-information--fault-address-information--and-preferred-return-address?lang=en#bcgcfdcg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-9-Watchpoint-exceptions/-D2-9-8-Exception-syndrome-information--fault-address-information--and-preferred-return-address?lang=en#bcgcfdcg">异常综合征信息、故障地址信息和首选返回地址</a>。

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-9-Watchpoint-exceptions/-D2-9-5-Watchpoint-data-address-comparisons?lang=en#bcgfghff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-9-Watchpoint-exceptions/-D2-9-5-Watchpoint-data-address-comparisons?lang=en#bcgfghff">观察点数据地址比较</a>。

###### FEAT_CPA，检查指针算术指令

FEAT_CPA 引入了对检查指针算术（Checked Pointer Arithmetic）指令的支持。

该特性仅在 AArch64 状态下受支持。

FEAT_CPA 自 Armv9.4 起为 <span class="small">OPTIONAL</span>。

FEAT_CPA 自 Armv9.5 起为强制。

以下字段标识 FEAT_CPA 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-88-ID-AA64ISAR3-EL1--AArch64-Instruction-Set-Attribute-Register-3?lang=en#reg_aarch64_id_aa64isar3_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-88-ID-AA64ISAR3-EL1--AArch64-Instruction-Set-Attribute-Register-3?lang=en#reg_aarch64_id_aa64isar3_el1">ID_AA64ISAR3_EL1</a>.CPA.

> #### 注
>
> 启用检查指针算术的支持由 FEAT_CPA2 添加。

更多信息请参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-11-Checked-Pointer-Arithmetic?lang=en#mdsec_checked_pointer_arithmetic" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-11-Checked-Pointer-Arithmetic?lang=en#mdsec_checked_pointer_arithmetic">检查指针算术</a>。

###### FEAT_CPA2，检查指针算术

FEAT_CPA2 引入了对启用检查指针算术的支持。检查指针算术检测并报告以下损坏情况：

- 指针的高 8 位。

- 导致计算出无效数组索引的乘法溢出。

该特性仅在 AArch64 状态下受支持。

FEAT_CPA2 自 Armv9.4 起为 <span class="small">OPTIONAL</span>。

如果实现了 FEAT_CPA2，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_cpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_cpa">FEAT_CPA</a>。

如果实现了 FEAT_CPA2，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_sctlr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_sctlr2">FEAT_SCTLR2</a>。

以下字段标识 FEAT_CPA2 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-88-ID-AA64ISAR3-EL1--AArch64-Instruction-Set-Attribute-Register-3?lang=en#reg_aarch64_id_aa64isar3_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-88-ID-AA64ISAR3-EL1--AArch64-Instruction-Set-Attribute-Register-3?lang=en#reg_aarch64_id_aa64isar3_el1">ID_AA64ISAR3_EL1</a>.CPA.

更多信息请参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-11-Checked-Pointer-Arithmetic?lang=en#mdsec_checked_pointer_arithmetic" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-11-Checked-Pointer-Arithmetic?lang=en#mdsec_checked_pointer_arithmetic">检查指针算术</a>。

###### FEAT_E3DSE，委托 SError 异常注入

FEAT_E3DSE 为 EL3 提供了一种称为委托 SError（delegated SError）的 SError 注入机制。

该特性仅在 AArch64 状态下受支持。

FEAT_E3DSE 自 Armv9.4 起为 <span class="small">OPTIONAL</span>。

在 Armv9.5 实现中，如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_aa64el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_aa64el3">FEAT_AA64EL3</a>，则实现了 FEAT_E3DSE。

以下字段标识 FEAT_E3DSE 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-93-ID-AA64MMFR4-EL1--AArch64-Memory-Model-Feature-Register-4?lang=en#reg_aarch64_id_aa64mmfr4_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-93-ID-AA64MMFR4-EL1--AArch64-Memory-Model-Feature-Register-4?lang=en#reg_aarch64_id_aa64mmfr4_el1">ID_AA64MMFR4_EL1</a>.E3DSE.

更多信息请参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#beiccadh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#beiccadh">异步异常类型</a>。

###### FEAT_ETS3，增强转换同步 3

FEAT_ETS3 引入了针对转换表遍历的增强内存访问排序要求。

该特性在 AArch64 和 AArch32 两种状态下均受支持。

FEAT_ETS3 自 Armv8.0 起为 <span class="small">OPTIONAL</span>。

FEAT_ETS3 自 Armv9.5 起为强制。

如果实现了 FEAT_ETS3，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_ets2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_ets2">FEAT_ETS2</a>。

以下字段标识 FEAT_ETS3 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-90-ID-AA64MMFR1-EL1--AArch64-Memory-Model-Feature-Register-1?lang=en#reg_aarch64_id_aa64mmfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-90-ID-AA64MMFR1-EL1--AArch64-Memory-Model-Feature-Register-1?lang=en#reg_aarch64_id_aa64mmfr1_el1">ID_AA64MMFR1_EL1</a>.ETS.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-114-ID-MMFR5-EL1--AArch32-Memory-Model-Feature-Register-5?lang=en#reg_aarch64_id_mmfr5_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-114-ID-MMFR5-EL1--AArch32-Memory-Model-Feature-Register-5?lang=en#reg_aarch64_id_mmfr5_el1">ID_MMFR5_EL1</a>.ETS.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-98-ID-MMFR5--Memory-Model-Feature-Register-5?lang=en#reg_aarch32_id_mmfr5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-98-ID-MMFR5--Memory-Model-Feature-Register-5?lang=en#reg_aarch32_id_mmfr5">ID_MMFR5</a>.ETS.

更多信息请参见：

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh">形式并发模型定义的排序要求</a>。

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-6-Translation-table-walk-properties?lang=en#mdsec_ordering_of_memory_accesses_from_translation_table_walks" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-6-Translation-table-walk-properties?lang=en#mdsec_ordering_of_memory_accesses_from_translation_table_walks">来自转换表遍历的内存访问的排序</a>。

- <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-4-Ordering-of-translation-table-walks?lang=en#chdghdba" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-4-Ordering-of-translation-table-walks?lang=en#chdghdba">转换表遍历的排序</a>。

###### FEAT_FAMINMAX，浮点最大和最小绝对值指令

FEAT_FAMINMAX 引入了 Advanced SIMD、SVE 和 SME 的 `FAMAX` 和 `FAMIN` 指令，用于计算浮点最大和最小绝对值。

FEAT_FAMINMAX 自 Armv9.2 起为 <span class="small">OPTIONAL</span>。

在 Armv9.5 实现中，如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_fp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_fp">FEAT_FP</a>，则实现了 FEAT_FAMINMAX。

如果实现了 FEAT_FAMINMAX，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_advsimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_advsimd">FEAT_AdvSIMD</a>、<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_sve2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_sve2">FEAT_SVE2</a> 或 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a>。

以下字段标识 FEAT_FAMINMAX 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-88-ID-AA64ISAR3-EL1--AArch64-Instruction-Set-Attribute-Register-3?lang=en#reg_aarch64_id_aa64isar3_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-88-ID-AA64ISAR3-EL1--AArch64-Instruction-Set-Attribute-Register-3?lang=en#reg_aarch64_id_aa64isar3_el1">ID_AA64ISAR3_EL1</a>.FAMINMAX.

更多信息请参见：

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-8-Data-processing---SIMD-and-floating-point/-C3-8-13-SIMD-arithmetic?lang=en#cjajahbi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-8-Data-processing---SIMD-and-floating-point/-C3-8-13-SIMD-arithmetic?lang=en#cjajahbi">SIMD 算术</a>。

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-10-Data-processing---SVE2/-C3-10-16-Floating-point-minimum-maximum-absolute-value?lang=en#sve2_floatingpoint_minmax_absolute_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-10-Data-processing---SVE2/-C3-10-16-Floating-point-minimum-maximum-absolute-value?lang=en#sve2_floatingpoint_minmax_absolute_value">浮点最小/最大绝对值</a>。

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-11-Data-processing---SME--SME2/-C3-11-11-Multi-vector-minimum-maximum?lang=en#babgebedf6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-11-Data-processing---SME--SME2/-C3-11-11-Multi-vector-minimum-maximum?lang=en#babgebedf6">多向量最小/最大</a>。

###### FEAT_FGWTE3，细粒度写陷入 EL3

FEAT_FGWTE3 引入了对 EL3 处针对各个 \*\_EL3 系统寄存器的写访问的陷入。这些陷入独立于现有控制。控制寄存器 FGWTE3_EL3 中的位为粘滞位（sticky），写入 0 会被忽略。

该特性仅在 AArch64 状态下受支持。

FEAT_FGWTE3 自 Armv9.4 起为 <span class="small">OPTIONAL</span>。

如果实现了 FEAT_FGWTE3，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_el3">FEAT_EL3</a>。

以下字段标识 FEAT_FGWTE3 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-93-ID-AA64MMFR4-EL1--AArch64-Memory-Model-Feature-Register-4?lang=en#reg_aarch64_id_aa64mmfr4_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-93-ID-AA64MMFR4-EL1--AArch64-Memory-Model-Feature-Register-4?lang=en#reg_aarch64_id_aa64mmfr4_el1">ID_AA64MMFR4_EL1</a>.FGWTE3.

更多信息请参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-8-Configurable-instruction-controls?lang=en#el3_configurable_instruction_controls" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-8-Configurable-instruction-controls?lang=en#el3_configurable_instruction_controls">EL3 可配置指令控制</a>。

###### FEAT_FP8，FP8 转换指令

FEAT_FP8 引入了以下内容：

- 用于 FP8 指令的 OFP8 格式 E5M2 和 E4M3。
- Advanced SIMD：FP8 转换指令和一条浮点缩放 `FSCALE` 指令。
- SME：FP8 转换指令和浮点缩放 `FSCALE` 指令。
- SVE：FP8 转换指令。

FEAT_FP8 自 Armv9.2 起为 <span class="small">OPTIONAL</span>。

如果实现了 FEAT_FP8，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_fpmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_fpmr">FEAT_FPMR</a>。

如果实现了 FEAT_FP8，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_faminmax" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_faminmax">FEAT_FAMINMAX</a>。

如果实现了 FEAT_FP8，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_lut" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_lut">FEAT_LUT</a>。

如果实现了 FEAT_FP8，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_bf16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_bf16">FEAT_BF16</a>。

如果实现了 FEAT_FP8，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_advsimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_advsimd">FEAT_AdvSIMD</a>、<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_sve2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_sve2">FEAT_SVE2</a> 或 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a>。

以下字段标识 FEAT_FP8 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-84-ID-AA64FPFR0-EL1--AArch64-Floating-point-Feature-Register-0?lang=en#reg_aarch64_id_aa64fpfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-84-ID-AA64FPFR0-EL1--AArch64-Floating-point-Feature-Register-0?lang=en#reg_aarch64_id_aa64fpfr0_el1">ID_AA64FPFR0_EL1</a>.F8CVT.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-84-ID-AA64FPFR0-EL1--AArch64-Floating-point-Feature-Register-0?lang=en#reg_aarch64_id_aa64fpfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-84-ID-AA64FPFR0-EL1--AArch64-Floating-point-Feature-Register-0?lang=en#reg_aarch64_id_aa64fpfr0_el1">ID_AA64FPFR0_EL1</a>.F8E4M3.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-84-ID-AA64FPFR0-EL1--AArch64-Floating-point-Feature-Register-0?lang=en#reg_aarch64_id_aa64fpfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-84-ID-AA64FPFR0-EL1--AArch64-Floating-point-Feature-Register-0?lang=en#reg_aarch64_id_aa64fpfr0_el1">ID_AA64FPFR0_EL1</a>.F8E5M2.

更多信息请参见：

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-7-FP8-floating-point-formats?lang=en#fp8_floatingpoint_formats" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-7-FP8-floating-point-formats?lang=en#fp8_floatingpoint_formats">FP8 浮点格式</a>。

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-5-Summary-of-FP8-instruction-behaviors?lang=en#fp8_instruction_behaviors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-5-Summary-of-FP8-instruction-behaviors?lang=en#fp8_instruction_behaviors">FP8 指令行为总结</a>。

- 对于 Advanced SIMD，参见 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-8-Data-processing---SIMD-and-floating-point/-C3-8-21-SIMD-conversions?lang=en#simd_fp8_conversions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-8-Data-processing---SIMD-and-floating-point/-C3-8-21-SIMD-conversions?lang=en#simd_fp8_conversions">FP8 浮点转换</a>。

- 对于 SVE，参见 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-10-Data-processing---SVE2/-C3-10-13-Conversions?lang=en#sve_fp8_conversions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-10-Data-processing---SVE2/-C3-10-13-Conversions?lang=en#sve_fp8_conversions">FP8 浮点转换</a>。

- 对于 SME，参见 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-11-Data-processing---SME--SME2/-C3-11-5-Floating-point-conversions?lang=en#sme_fp8_conversions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-11-Data-processing---SME--SME2/-C3-11-5-Floating-point-conversions?lang=en#sme_fp8_conversions">FP8 浮点转换</a>。

- *OCP 8 位浮点规范（OFP8）*。

###### FEAT_FP8DOT2，FP8 2 路点积到半精度指令

FEAT_FP8DOT2 引入了 Advanced SIMD 的 FP8 到半精度 2 路点积指令。

如果实现了 FEAT_SVE2，FEAT_FP8DOT2 还会实现这些指令的 SVE 版本。

> #### 注
>
> 该特性不启用在 Streaming SVE 模式下执行这些 SVE 指令。

FEAT_FP8DOT2 自 Armv9.2 起为 <span class="small">OPTIONAL</span>。

如果实现了 FEAT_FP8DOT2，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_fp8dot4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_fp8dot4">FEAT_FP8DOT4</a>。

如果实现了 FEAT_FP8DOT2，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_advsimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_advsimd">FEAT_AdvSIMD</a> 或 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_sve2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_sve2">FEAT_SVE2</a>。

以下字段标识 FEAT_FP8DOT2 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-84-ID-AA64FPFR0-EL1--AArch64-Floating-point-Feature-Register-0?lang=en#reg_aarch64_id_aa64fpfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-84-ID-AA64FPFR0-EL1--AArch64-Floating-point-Feature-Register-0?lang=en#reg_aarch64_id_aa64fpfr0_el1">ID_AA64FPFR0_EL1</a>.F8DP2.

更多信息请参见：

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-5-Summary-of-FP8-instruction-behaviors?lang=en#fp8_instruction_behaviors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-5-Summary-of-FP8-instruction-behaviors?lang=en#fp8_instruction_behaviors">FP8 指令行为总结</a>。

- 对于 Advanced SIMD，参见 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-8-Data-processing---SIMD-and-floating-point/-C3-8-24-SIMD-dot-product?lang=en#simd_fp8_dot_product" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-8-Data-processing---SIMD-and-floating-point/-C3-8-24-SIMD-dot-product?lang=en#simd_fp8_dot_product">FP8 浮点点积</a>。

- 对于 SVE，参见 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-10-Data-processing---SVE2/-C3-10-27-Dot-product?lang=en#sve_fp8_dot_product" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-10-Data-processing---SVE2/-C3-10-27-Dot-product?lang=en#sve_fp8_dot_product">FP8 浮点点积</a>。

###### FEAT_FP8DOT4，FP8 4 路点积到单精度指令

FEAT_FP8DOT4 引入了以下内容：

- Advanced SIMD：FP8 到单精度 4 路点积指令。

- SVE：SVE 的 FP8 到单精度 4 路点积指令。

> #### 注
>
> 该特性不启用在 Streaming SVE 模式下执行这些 SVE 指令。

FEAT_FP8DOT4 自 Armv9.2 起为 <span class="small">OPTIONAL</span>。

如果实现了 FEAT_FP8DOT4，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_fp8fma" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_fp8fma">FEAT_FP8FMA</a>。

如果实现了 FEAT_FP8DOT4，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_advsimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_advsimd">FEAT_AdvSIMD</a> 或 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_sve2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_sve2">FEAT_SVE2</a>。

以下字段标识 FEAT_FP8DOT4 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-84-ID-AA64FPFR0-EL1--AArch64-Floating-point-Feature-Register-0?lang=en#reg_aarch64_id_aa64fpfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-84-ID-AA64FPFR0-EL1--AArch64-Floating-point-Feature-Register-0?lang=en#reg_aarch64_id_aa64fpfr0_el1">ID_AA64FPFR0_EL1</a>.F8DP4.

更多信息请参见：

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-5-Summary-of-FP8-instruction-behaviors?lang=en#fp8_instruction_behaviors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-5-Summary-of-FP8-instruction-behaviors?lang=en#fp8_instruction_behaviors">FP8 指令行为总结</a>。

- 对于 Advanced SIMD，参见 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-8-Data-processing---SIMD-and-floating-point/-C3-8-24-SIMD-dot-product?lang=en#simd_fp8_dot_product" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-8-Data-processing---SIMD-and-floating-point/-C3-8-24-SIMD-dot-product?lang=en#simd_fp8_dot_product">FP8 浮点点积</a>。

- 对于 SVE，参见 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-10-Data-processing---SVE2/-C3-10-27-Dot-product?lang=en#sve_fp8_dot_product" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-10-Data-processing---SVE2/-C3-10-27-Dot-product?lang=en#sve_fp8_dot_product">FP8 浮点点积</a>。

###### FEAT_FP8FMA，FP8 乘加到半精度和单精度指令

FEAT_FP8FMA 引入了以下内容：

- Advanced SIMD：FP8 到半精度和单精度乘加指令。

- SVE：FP8 到半精度和单精度乘加指令。

> #### 注
>
> 该特性不启用在 Streaming SVE 模式下执行这些 SVE 指令。

FEAT_FP8FMA 自 Armv9.2 起为 <span class="small">OPTIONAL</span>。

如果实现了 FEAT_FP8FMA，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_fp8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_fp8">FEAT_FP8</a>。

如果实现了 FEAT_FP8FMA，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_advsimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_advsimd">FEAT_AdvSIMD</a> 或 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_sve2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_sve2">FEAT_SVE2</a>。

以下字段标识 FEAT_FP8FMA 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-84-ID-AA64FPFR0-EL1--AArch64-Floating-point-Feature-Register-0?lang=en#reg_aarch64_id_aa64fpfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-84-ID-AA64FPFR0-EL1--AArch64-Floating-point-Feature-Register-0?lang=en#reg_aarch64_id_aa64fpfr0_el1">ID_AA64FPFR0_EL1</a>.F8FMA.

更多信息请参见：

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-5-Summary-of-FP8-instruction-behaviors?lang=en#fp8_instruction_behaviors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-5-Summary-of-FP8-instruction-behaviors?lang=en#fp8_instruction_behaviors">FP8 指令行为总结</a>。

- 对于 Advanced SIMD，参见 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-8-Data-processing---SIMD-and-floating-point/-C3-8-29-SIMD-multiply-accumulate?lang=en#simd_fp8_multiplyaccumulate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-8-Data-processing---SIMD-and-floating-point/-C3-8-29-SIMD-multiply-accumulate?lang=en#simd_fp8_multiplyaccumulate">FP8 浮点加宽乘加</a>。

- 对于 SVE，参见 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-10-Data-processing---SVE2/-C3-10-14-Multiply-accumulate?lang=en#sve_fp8_multiplyaccumulate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-10-Data-processing---SVE2/-C3-10-14-Multiply-accumulate?lang=en#sve_fp8_multiplyaccumulate">FP8 浮点加宽乘加</a>。

###### FEAT_FPMR，浮点模式寄存器

FEAT_FPMR 引入了特殊用途寄存器 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr">FPMR</a>。

FEAT_FPMR 自 Armv9.2 起为 <span class="small">OPTIONAL</span>。

如果实现了 FEAT_FPMR，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_advsimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_advsimd">FEAT_AdvSIMD</a>。

当实现了 FEAT_FPMR 和 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_el2">FEAT_EL2</a> 时，实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_fgt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_fgt">FEAT_FGT</a>。

当实现了 FEAT_FPMR 和 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_el2">FEAT_EL2</a> 时，实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_hcx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_hcx">FEAT_HCX</a>。

以下字段标识 FEAT_FPMR 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-96-ID-AA64PFR2-EL1--AArch64-Processor-Feature-Register-2?lang=en#reg_aarch64_id_aa64pfr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-96-ID-AA64PFR2-EL1--AArch64-Processor-Feature-Register-2?lang=en#reg_aarch64_id_aa64pfr2_el1">ID_AA64PFR2_EL1</a>.FPMR.

更多信息请参见 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-5-Summary-of-FP8-instruction-behaviors?lang=en#fp8_instruction_behaviors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-5-Summary-of-FP8-instruction-behaviors?lang=en#fp8_instruction_behaviors">FP8 指令行为总结</a>。

###### FEAT_HACDBS，清理脏状态的硬件加速器

FEAT_HACDBS 引入了清理脏状态（Dirty state）的硬件加速器，它增强了将 stage 2 描述符从 writable-dirty 更新为 writable-clean 的过程。

该特性仅在 AArch64 状态下受支持。

FEAT_HACDBS 自 Armv9.4 起为 <span class="small">OPTIONAL</span>。

如果实现了 FEAT_HACDBS，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_hdbss" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_hdbss">FEAT_HDBSS</a>。

以下字段标识 FEAT_HACDBS 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-93-ID-AA64MMFR4-EL1--AArch64-Memory-Model-Feature-Register-4?lang=en#reg_aarch64_id_aa64mmfr4_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-93-ID-AA64MMFR4-EL1--AArch64-Memory-Model-Feature-Register-4?lang=en#reg_aarch64_id_aa64mmfr4_el1">ID_AA64MMFR4_EL1</a>.HACDBS.

更多信息请参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#hardware_accelerator_for_cleaning_dirty_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#hardware_accelerator_for_cleaning_dirty_state">清理脏状态的硬件加速器</a>。

###### FEAT_HDBSS，硬件脏状态跟踪结构

FEAT_HDBSS 引入了硬件脏状态跟踪结构，它增强了对 stage 2 转换表描述符脏状态的跟踪。

该特性仅在 AArch64 状态下受支持。

FEAT_HDBSS 自 Armv9.4 起为 <span class="small">OPTIONAL</span>。

如果实现了 FEAT_HDBSS，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_haft" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_haft">FEAT_HAFT</a>。

如果实现了 FEAT_HDBSS，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_aa64el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_aa64el2">FEAT_AA64EL2</a>。

以下字段标识 FEAT_HDBSS 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-90-ID-AA64MMFR1-EL1--AArch64-Memory-Model-Feature-Register-1?lang=en#reg_aarch64_id_aa64mmfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-90-ID-AA64MMFR1-EL1--AArch64-Memory-Model-Feature-Register-1?lang=en#reg_aarch64_id_aa64mmfr1_el1">ID_AA64MMFR1_EL1</a>.HAFDBS.

更多信息请参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#hardware_dirty_state_tracking_structure" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#hardware_dirty_state_tracking_structure">硬件脏状态跟踪结构</a>。

###### FEAT_LUT，带 2 位和 4 位索引的查找表指令

FEAT_LUT 引入了以下带 2 位和 4 位索引的查找表指令：

- Advanced SIMD 的 `LUTI2` 和 `LUTI4` 指令。

- 如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_sve2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_sve2">FEAT_SVE2</a>，则为 PE 不处于 Streaming SVE 模式时的 SVE `LUTI2` 和 `LUTI4` 指令。

- 如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a>，则为 PE 处于 Streaming SVE 模式时的 SVE `LUTI2` 和 `LUTI4` 指令。

FEAT_LUT 自 Armv9.2 起为 <span class="small">OPTIONAL</span>。

在 Armv9.5 实现中，如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_advsimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_advsimd">FEAT_AdvSIMD</a>，则实现了 FEAT_LUT。

如果实现了 FEAT_LUT，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_advsimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_advsimd">FEAT_AdvSIMD</a>、<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_sve2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_sve2">FEAT_SVE2</a> 或 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a>。

以下字段标识 FEAT_LUT 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-87-ID-AA64ISAR2-EL1--AArch64-Instruction-Set-Attribute-Register-2?lang=en#reg_aarch64_id_aa64isar2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-87-ID-AA64ISAR2-EL1--AArch64-Instruction-Set-Attribute-Register-2?lang=en#reg_aarch64_id_aa64isar2_el1">ID_AA64ISAR2_EL1</a>.LUT.

更多信息请参见：

- 对于 Advanced SIMD，参见 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-8-Data-processing---SIMD-and-floating-point/-C3-8-27-SIMD-table-lookup?lang=en#simd_lookup_table_read" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-8-Data-processing---SIMD-and-floating-point/-C3-8-27-SIMD-table-lookup?lang=en#simd_lookup_table_read">使用 2 位或 4 位索引的查找表</a>。

- 对于 SVE，参见 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-10-Data-processing---SVE2/-C3-10-21-Table-lookup?lang=en#sve_lookup_table_read" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-10-Data-processing---SVE2/-C3-10-21-Table-lookup?lang=en#sve_lookup_table_read">使用 2 位或 4 位索引的查找表</a>。

###### FEAT_PAuth_LR，允许使用 SP 和 PC 作为 diversifier 对 LR 签名的指针认证指令

FEAT_PAuth_LR 引入了允许将 SP 的值以及一个 PC 相对指令地址作为 diversifier（多样化因子）对 LR 中的 64 位值进行签名的指令。

该特性仅在 AArch64 状态下受支持。

FEAT_PAuth_LR 自 Armv9.4 起为 <span class="small">OPTIONAL</span>。

如果实现了 FEAT_PAuth_LR，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_fpaccombine" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_fpaccombine">FEAT_FPACCOMBINE</a>。

如果实现了 FEAT_PAuth_LR，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_sctlr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_sctlr2">FEAT_SCTLR2</a>。

当实现了 FEAT_PAuth_LR 和 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_aa64el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_aa64el2">FEAT_AA64EL2</a> 时，实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_hcx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_hcx">FEAT_HCX</a>。

以下字段标识 FEAT_PAuth_LR 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-88-ID-AA64ISAR3-EL1--AArch64-Instruction-Set-Attribute-Register-3?lang=en#reg_aarch64_id_aa64isar3_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-88-ID-AA64ISAR3-EL1--AArch64-Instruction-Set-Attribute-Register-3?lang=en#reg_aarch64_id_aa64isar3_el1">ID_AA64ISAR3_EL1</a>.PACM.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1">ID_AA64ISAR1_EL1</a>.APA.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1">ID_AA64ISAR1_EL1</a>.API.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-87-ID-AA64ISAR2-EL1--AArch64-Instruction-Set-Attribute-Register-2?lang=en#reg_aarch64_id_aa64isar2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-87-ID-AA64ISAR2-EL1--AArch64-Instruction-Set-Attribute-Register-2?lang=en#reg_aarch64_id_aa64isar2_el1">ID_AA64ISAR2_EL1</a>.APA3.

###### FEAT_PMUv3_SME，面向 SME 的性能监视扩展

FEAT_PMUv3_SME 支持通过过滤来控制在 Streaming 和 Non-streaming SVE 模式下的事件计数。

该特性仅在 AArch64 状态下受支持。

FEAT_PMUv3_SME 自 Armv9.4 起为 <span class="small">OPTIONAL</span>。

在 Armv9.5 实现中，如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3">FEAT_PMUv3</a> 和 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme">FEAT_SME</a>，则实现了 FEAT_PMUv3_SME。

如果实现了 FEAT_PMUv3_SME，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3">FEAT_PMUv3</a>。

如果实现了 FEAT_PMUv3_SME，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme">FEAT_SME</a>。

以下字段标识 FEAT_PMUv3_SME 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-18-PMMIR-EL1--Performance-Monitors-Machine-Identification-Register?lang=en#reg_aarch64_pmmir_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-18-PMMIR-EL1--Performance-Monitors-Machine-Identification-Register?lang=en#reg_aarch64_pmmir_el1">PMMIR_EL1</a>.SME.

- PMMIR.SME.

更多信息请参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-7-Event-filtering/-D13-7-2-Filtering-by-SVE-Streaming-mode?lang=en#filtering_by_sve_streaming_mode" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-7-Event-filtering/-D13-7-2-Filtering-by-SVE-Streaming-mode?lang=en#filtering_by_sve_streaming_mode">按 SVE Streaming 模式过滤</a>。

###### FEAT_PMUv3_TH2，性能监视事件计数器链接扩展

FEAT_PMUv3_TH2 扩展了性能监视扩展，增加了对事件计数器进行编程以统计两个事件逻辑组合的能力。

该特性在 AArch64 和 AArch32 两种状态下均受支持。<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_th_condition" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_th_condition">阈值条件</a>控制仅在 AArch64 状态下可访问。但<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_th_condition" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_th_condition">阈值条件</a>在 AArch32 状态下仍然适用。

FEAT_PMUv3_TH2 自 Armv9.4 起为 <span class="small">OPTIONAL</span>。

如果实现了 FEAT_PMUv3_TH2，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3_th" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3_th">FEAT_PMUv3_TH</a>。

如果实现了 FEAT_PMUv3_TH2，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pmuv3_edge" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pmuv3_edge">FEAT_PMUv3_EDGE</a>。

以下字段标识 FEAT_PMUv3_TH2 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-18-PMMIR-EL1--Performance-Monitors-Machine-Identification-Register?lang=en#reg_aarch64_pmmir_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-18-PMMIR-EL1--Performance-Monitors-Machine-Identification-Register?lang=en#reg_aarch64_pmmir_el1">PMMIR_EL1</a>.EDGE.

- PMMIR.EDGE.

更多信息请参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#cacbgfjeg4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#cacbgfjeg4">事件阈值与边沿计数</a>。

###### FEAT_RME_GPC2，RME 粒度保护检查 2 扩展

FEAT_RME_GPC2 为 GPC 引入了两种支持内存隔离模型的机制：

- 仅 Non-secure 的 GPI 编码。

- 物理地址空间禁用。

该特性仅在 AArch64 状态下受支持。

FEAT_RME_GPC2 自 Armv9.4 起为 <span class="small">OPTIONAL</span>。

如果实现了 FEAT_RME_GPC2，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a>。

以下字段标识 FEAT_RME_GPC2 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-94-ID-AA64PFR0-EL1--AArch64-Processor-Feature-Register-0?lang=en#reg_aarch64_id_aa64pfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-94-ID-AA64PFR0-EL1--AArch64-Processor-Feature-Register-0?lang=en#reg_aarch64_id_aa64pfr0_el1">ID_AA64PFR0_EL1</a>.RME.

更多信息请参见：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D9-The-Granule-Protection-Check-Mechanism/-D9-4-GPC-faults?lang=en#mdsec_gpc_faults" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D9-The-Granule-Protection-Check-Mechanism/-D9-4-GPC-faults?lang=en#mdsec_gpc_faults">GPC 故障</a>。

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D9-The-Granule-Protection-Check-Mechanism/-D9-6-GPT-formats/-D9-6-5-GPI-field-encoding-in-GPT-descriptors?lang=en#mdsec_gpi_field_encoding_in_gpt_descriptors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D9-The-Granule-Protection-Check-Mechanism/-D9-6-GPT-formats/-D9-6-5-GPI-field-encoding-in-GPT-descriptors?lang=en#mdsec_gpi_field_encoding_in_gpt_descriptors">GPT 描述符中的 GPI 字段编码</a>。

###### FEAT_SME_F8F16，SME2 以 ZA 为目标的 FP8 乘加、点积和外积到半精度指令

FEAT_SME_F8F16 引入了以下 SME 指令：

- 以 ZA 为目标的 FP8 到半精度乘加、点积和外积指令。
- 以 ZA 为目标的多向量非加宽半精度 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-59-FADD?lang=en#isa_fadd_za_zw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-59-FADD?lang=en#isa_fadd_za_zw">FADD</a> 和 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-127-FSUB?lang=en#isa_fsub_za_zw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-127-FSUB?lang=en#isa_fsub_za_zw">FSUB</a> 指令。

FEAT_SME_F8F16 自 Armv9.2 起为 <span class="small">OPTIONAL</span>。

如果实现了 FEAT_SME_F8F16，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_sme_f8f32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_sme_f8f32">FEAT_SME_F8F32</a>。

以下字段标识 FEAT_SME_F8F16 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-97-ID-AA64SMFR0-EL1--SME-Feature-ID-Register-0?lang=en#reg_aarch64_id_aa64smfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-97-ID-AA64SMFR0-EL1--SME-Feature-ID-Register-0?lang=en#reg_aarch64_id_aa64smfr0_el1">ID_AA64SMFR0_EL1</a>.F8F16.

更多信息请参见：

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-5-Summary-of-FP8-instruction-behaviors?lang=en#fp8_instruction_behaviors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-5-Summary-of-FP8-instruction-behaviors?lang=en#fp8_instruction_behaviors">FP8 指令行为总结</a>。

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-11-Data-processing---SME--SME2/-C3-11-13-Multi-vector-multiply-accumulate?lang=en#sme_fp8_multiplyaccumulate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-11-Data-processing---SME--SME2/-C3-11-13-Multi-vector-multiply-accumulate?lang=en#sme_fp8_multiplyaccumulate">FP8 浮点加宽乘加</a>。

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-11-Data-processing---SME--SME2/-C3-11-2-Floating-point-dot-product?lang=en#sme_fp8_dot_product" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-11-Data-processing---SME--SME2/-C3-11-2-Floating-point-dot-product?lang=en#sme_fp8_dot_product">FP8 浮点点积</a>。

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-11-Data-processing---SME--SME2/-C3-11-17-Outer-product?lang=en#sme_fp8_outer_product" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-11-Data-processing---SME--SME2/-C3-11-17-Outer-product?lang=en#sme_fp8_outer_product">FP8 浮点外积</a>。

###### FEAT_SME_F8F32，SME2 以 ZA 为目标的 FP8 乘加、点积和外积到单精度指令

FEAT_SME_F8F32 引入了 SME 的以 ZA 为目标的 FP8 到单精度乘加、点积和外积指令。

FEAT_SME_F8F32 自 Armv9.2 起为 <span class="small">OPTIONAL</span>。

如果实现了 FEAT_SME_F8F32，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a>。

如果实现了 FEAT_SME_F8F32，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_fp8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_fp8">FEAT_FP8</a>。

以下字段标识 FEAT_SME_F8F32 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-97-ID-AA64SMFR0-EL1--SME-Feature-ID-Register-0?lang=en#reg_aarch64_id_aa64smfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-97-ID-AA64SMFR0-EL1--SME-Feature-ID-Register-0?lang=en#reg_aarch64_id_aa64smfr0_el1">ID_AA64SMFR0_EL1</a>.F8F32.

更多信息请参见：

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-5-Summary-of-FP8-instruction-behaviors?lang=en#fp8_instruction_behaviors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-5-Summary-of-FP8-instruction-behaviors?lang=en#fp8_instruction_behaviors">FP8 指令行为总结</a>。

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-11-Data-processing---SME--SME2/-C3-11-13-Multi-vector-multiply-accumulate?lang=en#sme_fp8_multiplyaccumulate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-11-Data-processing---SME--SME2/-C3-11-13-Multi-vector-multiply-accumulate?lang=en#sme_fp8_multiplyaccumulate">FP8 浮点加宽乘加</a>。

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-11-Data-processing---SME--SME2/-C3-11-2-Floating-point-dot-product?lang=en#sme_fp8_dot_product" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-11-Data-processing---SME--SME2/-C3-11-2-Floating-point-dot-product?lang=en#sme_fp8_dot_product">FP8 浮点点积</a>。

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-11-Data-processing---SME--SME2/-C3-11-17-Outer-product?lang=en#sme_fp8_outer_product" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-11-Data-processing---SME--SME2/-C3-11-17-Outer-product?lang=en#sme_fp8_outer_product">FP8 浮点外积</a>。

###### FEAT_SME_LUTv2，带 4 位索引和 8 位元素的查找表指令

FEAT_SME_LUTv2 引入了以下内容：

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-163-LUTI4--four-registers--8-bit-?lang=en#isa_luti4_mz4_ztmz2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-163-LUTI4--four-registers--8-bit-?lang=en#isa_luti4_mz4_ztmz2">LUTI4（四个寄存器，8 位）</a>指令。

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-196-MOVT--vector-to-table-?lang=en#isa_movt_zt_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-196-MOVT--vector-to-table-?lang=en#isa_movt_zt_z">MOVT（向量到表）</a>指令。

FEAT_SME_LUTv2 自 Armv9.2 起为 <span class="small">OPTIONAL</span>。

如果实现了 FEAT_SME_LUTv2，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a>。

以下字段标识 FEAT_SME_LUTv2 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-97-ID-AA64SMFR0-EL1--SME-Feature-ID-Register-0?lang=en#reg_aarch64_id_aa64smfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-97-ID-AA64SMFR0-EL1--SME-Feature-ID-Register-0?lang=en#reg_aarch64_id_aa64smfr0_el1">ID_AA64SMFR0_EL1</a>.LUTv2.

###### FEAT_SPE_ALTCLK，统计剖析备用时钟域扩展

FEAT_SPE_ALTCLK 支持在对包含异步加速器（例如<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#chdiagfeg1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#chdiagfeg1">流式模式计算单元</a>（SMCU））的 PE 进行剖析时，使用统计剖析扩展（Statistical Profiling Extension）收集时序数据。

该特性仅在 AArch64 状态下受支持。

FEAT_SPE_ALTCLK 自 Armv9.4 起为 <span class="small">OPTIONAL</span>。

如果实现了 FEAT_SPE_ALTCLK，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_spe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_spe">FEAT_SPE</a>。

以下字段标识 FEAT_SPE_ALTCLK 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-14-PMSIDR-EL1--Sampling-Profiling-ID-Register?lang=en#reg_aarch64_pmsidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-14-PMSIDR-EL1--Sampling-Profiling-ID-Register?lang=en#reg_aarch64_pmsidr_el1">PMSIDR_EL1</a>.ALTCLK.

更多信息请参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-1-Asynchronous-operation?lang=en#asynchronous_operation" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-1-Asynchronous-operation?lang=en#asynchronous_operation">异步操作</a>。

###### FEAT_SPE_EFT，统计剖析按类型扩展过滤

FEAT_SPE_EFT 扩展了 SPE 过滤，以支持对浮点和 SIMD 操作的针对性剖析。

该特性仅在 AArch64 状态下受支持。

FEAT_SPE_EFT 自 Armv9.4 起为 <span class="small">OPTIONAL</span>。

在 Armv9.5 实现中，如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_spe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_spe">FEAT_SPE</a>，则实现了 FEAT_SPE_EFT。

如果实现了 FEAT_SPE_EFT，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_spe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_spe">FEAT_SPE</a>。

如果实现了 FEAT_SPE_EFT，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_fpf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_fpf">FEAT_SPE_FPF</a>。

以下字段标识 FEAT_SPE_EFT 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-14-PMSIDR-EL1--Sampling-Profiling-ID-Register?lang=en#reg_aarch64_pmsidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-14-PMSIDR-EL1--Sampling-Profiling-ID-Register?lang=en#reg_aarch64_pmsidr_el1">PMSIDR_EL1</a>.EFT.

更多信息请参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-5-Filtering-sample-records/-D17-5-1-Filtering-by-operation-type?lang=en#filtering_by_operation_type" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-5-Filtering-sample-records/-D17-5-1-Filtering-by-operation-type?lang=en#filtering_by_operation_type">按操作类型过滤</a>。

###### FEAT_SPE_FPF，统计剖析浮点和 SIMD 标志扩展

FEAT_SPE_FPF 扩展了统计剖析扩展所记录的剖析信息，以识别被采样的标量浮点和 Advanced SIMD 指令。

该特性仅在 AArch64 状态下受支持。

FEAT_SPE_FPF 自 Armv9.4 起为 <span class="small">OPTIONAL</span>。

在 Armv9.5 实现中，如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_spe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_spe">FEAT_SPE</a>，则实现了 FEAT_SPE_FPF。

如果实现了 FEAT_SPE_FPF，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_spe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_spe">FEAT_SPE</a>。

如果实现了 FEAT_SPE_FPF，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft">FEAT_SPE_EFT</a>。

以下字段标识 FEAT_SPE_FPF 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-14-PMSIDR-EL1--Sampling-Profiling-ID-Register?lang=en#reg_aarch64_pmsidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-14-PMSIDR-EL1--Sampling-Profiling-ID-Register?lang=en#reg_aarch64_pmsidr_el1">PMSIDR_EL1</a>.FPF.

更多信息请参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-8-Additional-information-for-other-operations?lang=en#cacgidee" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-8-Additional-information-for-other-operations?lang=en#cacgidee">其他操作的附加信息</a>。

###### FEAT_SPE_SME，面向 SME 的统计剖析扩展

FEAT_SPE_SME 为使用统计剖析扩展对使用 SME 指令的软件进行剖析提供支持。

该特性仅在 AArch64 状态下受支持。

FEAT_SPE_SME 自 Armv9.2 起为 <span class="small">OPTIONAL</span>。

在 Armv9.5 实现中，如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_spev1p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_spev1p1">FEAT_SPEv1p1</a> 和 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme">FEAT_SME</a>，则实现了 FEAT_SPE_SME。

如果实现了 FEAT_SPE_SME，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_spev1p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_spev1p1">FEAT_SPEv1p1</a>。

如果实现了 FEAT_SPE_SME，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme">FEAT_SME</a>。

以下字段标识 FEAT_SPE_SME 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-14-PMSIDR-EL1--Sampling-Profiling-ID-Register?lang=en#reg_aarch64_pmsidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-14-PMSIDR-EL1--Sampling-Profiling-ID-Register?lang=en#reg_aarch64_pmsidr_el1">PMSIDR_EL1</a>.SME.

更多信息请参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacfbfid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacfbfid">每个被剖析的 SVE 和 SME 操作的附加信息</a>。

###### FEAT_SPMU2，系统性能监视扩展版本 2

FEAT_SPMU2 提供了在单次操作中将系统 PMU 中的多个事件计数器设置为零的功能。

该特性在 AArch64 和 AArch32 两种状态下均受支持。

FEAT_SPMU2 自 Armv9.4 起为 <span class="small">OPTIONAL</span>。

在 Armv9.5 实现中，如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_spmu" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_spmu">FEAT_SPMU</a>，则实现了 FEAT_SPMU2。

如果实现了 FEAT_SPMU2，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_spmu" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_spmu">FEAT_SPMU</a>。

以下字段标识 FEAT_SPMU2 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-82-ID-AA64DFR1-EL1--AArch64-Debug-Feature-Register-1?lang=en#reg_aarch64_id_aa64dfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-82-ID-AA64DFR1-EL1--AArch64-Debug-Feature-Register-1?lang=en#reg_aarch64_id_aa64dfr1_el1">ID_AA64DFR1_EL1</a>.SPMU.

更多信息请参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D15-The-System-Performance-Monitors-Extension/-D15-3-Accessing-System-PMUs/-D15-3-3-Zeroing-System-PMU-counters?lang=en#zeroing_system_pmu_counters" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D15-The-System-Performance-Monitors-Extension/-D15-3-Accessing-System-PMUs/-D15-3-3-Zeroing-System-PMU-counters?lang=en#zeroing_system_pmu_counters">将系统 PMU 计数器清零</a>。

###### FEAT_SSVE_FP8DOT2，Streaming SVE 模式下的 SVE FP8 2 路点积到半精度指令

FEAT_SSVE_FP8DOT2 支持在 Streaming SVE 模式下执行 SVE 的 FP8 到半精度 2 路点积指令。

FEAT_SSVE_FP8DOT2 自 Armv9.2 起为 <span class="small">OPTIONAL</span>。

如果实现了 FEAT_SSVE_FP8DOT2，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_ssve_fp8dot4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_ssve_fp8dot4">FEAT_SSVE_FP8DOT4</a>。

如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a> 和 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_fp8dot2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_fp8dot2">FEAT_FP8DOT2</a>，则实现了 FEAT_SSVE_FP8DOT2。

以下字段标识 FEAT_SSVE_FP8DOT2 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-97-ID-AA64SMFR0-EL1--SME-Feature-ID-Register-0?lang=en#reg_aarch64_id_aa64smfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-97-ID-AA64SMFR0-EL1--SME-Feature-ID-Register-0?lang=en#reg_aarch64_id_aa64smfr0_el1">ID_AA64SMFR0_EL1</a>.SF8DP2.

更多信息请参见：

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-5-Summary-of-FP8-instruction-behaviors?lang=en#fp8_instruction_behaviors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-5-Summary-of-FP8-instruction-behaviors?lang=en#fp8_instruction_behaviors">FP8 指令行为总结</a>。

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-10-Data-processing---SVE2/-C3-10-27-Dot-product?lang=en#sve_fp8_dot_product" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-10-Data-processing---SVE2/-C3-10-27-Dot-product?lang=en#sve_fp8_dot_product">FP8 浮点点积</a>。

###### FEAT_SSVE_FP8DOT4，Streaming SVE 模式下的 SVE2 FP8 4 路点积到单精度指令

FEAT_SSVE_FP8DOT4 支持在 Streaming SVE 模式下执行 SVE 的 FP8 到单精度 4 路点积指令。

FEAT_SSVE_FP8DOT4 自 Armv9.2 起为 <span class="small">OPTIONAL</span>。

如果实现了 FEAT_SSVE_FP8DOT4，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_ssve_fp8fma" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_ssve_fp8fma">FEAT_SSVE_FP8FMA</a>。

如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a> 和 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_fp8dot4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_fp8dot4">FEAT_FP8DOT4</a>，则实现了 FEAT_SSVE_FP8DOT4。

以下字段标识 FEAT_SSVE_FP8DOT4 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-97-ID-AA64SMFR0-EL1--SME-Feature-ID-Register-0?lang=en#reg_aarch64_id_aa64smfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-97-ID-AA64SMFR0-EL1--SME-Feature-ID-Register-0?lang=en#reg_aarch64_id_aa64smfr0_el1">ID_AA64SMFR0_EL1</a>.SF8DP4.

更多信息请参见：

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-5-Summary-of-FP8-instruction-behaviors?lang=en#fp8_instruction_behaviors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-5-Summary-of-FP8-instruction-behaviors?lang=en#fp8_instruction_behaviors">FP8 指令行为总结</a>。

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-10-Data-processing---SVE2/-C3-10-27-Dot-product?lang=en#sve_fp8_dot_product" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-10-Data-processing---SVE2/-C3-10-27-Dot-product?lang=en#sve_fp8_dot_product">FP8 浮点点积</a>。

###### FEAT_SSVE_FP8FMA，Streaming SVE 模式下的 SVE2 FP8 乘加到半精度和单精度指令

FEAT_SSVE_FP8FMA 支持在 Streaming SVE 模式下执行 SVE 的 FP8 到半精度和单精度乘加指令。

FEAT_SSVE_FP8FMA 自 Armv9.2 起为 <span class="small">OPTIONAL</span>。

如果实现了 FEAT_SSVE_FP8FMA，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_fp8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_fp8">FEAT_FP8</a>。

如果实现了 FEAT_SSVE_FP8FMA，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a>。

如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a> 和 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_fp8fma" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_fp8fma">FEAT_FP8FMA</a>，则实现了 FEAT_SSVE_FP8FMA。

以下字段标识 FEAT_SSVE_FP8FMA 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-97-ID-AA64SMFR0-EL1--SME-Feature-ID-Register-0?lang=en#reg_aarch64_id_aa64smfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-97-ID-AA64SMFR0-EL1--SME-Feature-ID-Register-0?lang=en#reg_aarch64_id_aa64smfr0_el1">ID_AA64SMFR0_EL1</a>.SF8FMA.

更多信息请参见：

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-5-Summary-of-FP8-instruction-behaviors?lang=en#fp8_instruction_behaviors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-5-Summary-of-FP8-instruction-behaviors?lang=en#fp8_instruction_behaviors">FP8 指令行为总结</a>。

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-10-Data-processing---SVE2/-C3-10-14-Multiply-accumulate?lang=en#sve_fp8_multiplyaccumulate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-10-Data-processing---SVE2/-C3-10-14-Multiply-accumulate?lang=en#sve_fp8_multiplyaccumulate">FP8 浮点加宽乘加</a>。

###### FEAT_STEP2，增强软件单步扩展

FEAT_STEP2 引入了如下支持：调试器可以在单步执行时控制 PE 所执行的指令，而无需修改内存中的指令。

该特性在 AArch64 和 AArch32 两种状态下均受支持。

FEAT_STEP2 自 Armv9.4 起为 <span class="small">OPTIONAL</span>。

FEAT_STEP2 自 Armv9.5 起为强制。

当实现了 FEAT_STEP2 和 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_el2">FEAT_EL2</a> 时，实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_fgt2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_fgt2">FEAT_FGT2</a>。

以下字段标识 FEAT_STEP2 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-83-ID-AA64DFR2-EL1--AArch64-Debug-Feature-Register-2?lang=en#reg_aarch64_id_aa64dfr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-83-ID-AA64DFR2-EL1--AArch64-Debug-Feature-Register-2?lang=en#reg_aarch64_id_aa64dfr2_el1">ID_AA64DFR2_EL1</a>.STEP.

更多信息请参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-11-Software-Step-exceptions/-D2-11-5-Behavior-in-the-active-not-pending-state?lang=en#cjaeafjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-11-Software-Step-exceptions/-D2-11-5-Behavior-in-the-active-not-pending-state?lang=en#cjaeafjc">active-not-pending 状态下的行为</a>。

###### FEAT_TLBIW，用于脏状态的 TLBI VMALL

FEAT_TLBIW 提供以下从 TLB 表项中移除 stage 2 脏状态的 TLBI 指令：

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-5-A64-System-instructions-for-TLB-maintenance/-C5-5-83-TLBI-VMALLWS2E1--TLBI-VMALLWS2E1NXS--TLB-Invalidate-stage-2-dirty-state-by-VMID--EL1-0?lang=en#reg_aarch64_tlbi_vmallws2e1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-5-A64-System-instructions-for-TLB-maintenance/-C5-5-83-TLBI-VMALLWS2E1--TLBI-VMALLWS2E1NXS--TLB-Invalidate-stage-2-dirty-state-by-VMID--EL1-0?lang=en#reg_aarch64_tlbi_vmallws2e1">TLBI VMALLWS2E1, TLBI VMALLWS2E1NXS</a>。

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-5-A64-System-instructions-for-TLB-maintenance/-C5-5-84-TLBI-VMALLWS2E1IS--TLBI-VMALLWS2E1ISNXS--TLB-Invalidate-stage-2-dirty-state-by-VMID--EL1-0--Inner-Shareable?lang=en#reg_aarch64_tlbi_vmallws2e1is" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-5-A64-System-instructions-for-TLB-maintenance/-C5-5-84-TLBI-VMALLWS2E1IS--TLBI-VMALLWS2E1ISNXS--TLB-Invalidate-stage-2-dirty-state-by-VMID--EL1-0--Inner-Shareable?lang=en#reg_aarch64_tlbi_vmallws2e1is">TLBI VMALLWS2E1IS, TLBI VMALLWS2E1ISNXS</a>。

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-5-A64-System-instructions-for-TLB-maintenance/-C5-5-85-TLBI-VMALLWS2E1OS--TLBI-VMALLWS2E1OSNXS--TLB-Invalidate-stage-2-write-permission-by-VMID--EL1-0--Outer-Shareable?lang=en#reg_aarch64_tlbi_vmallws2e1os" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-5-A64-System-instructions-for-TLB-maintenance/-C5-5-85-TLBI-VMALLWS2E1OS--TLBI-VMALLWS2E1OSNXS--TLB-Invalidate-stage-2-write-permission-by-VMID--EL1-0--Outer-Shareable?lang=en#reg_aarch64_tlbi_vmallws2e1os">TLBI VMALLWS2E1OS, TLBI VMALLWS2E1OSNXS</a>。

该特性仅在 AArch64 状态下受支持。

FEAT_TLBIW 自 Armv9.4 起为 <span class="small">OPTIONAL</span>。

如果实现了 FEAT_TLBIW，则实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_aa64el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_aa64el2">FEAT_AA64EL2</a>。

以下字段标识 FEAT_TLBIW 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-88-ID-AA64ISAR3-EL1--AArch64-Instruction-Set-Attribute-Register-3?lang=en#reg_aarch64_id_aa64isar3_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-88-ID-AA64ISAR3-EL1--AArch64-Instruction-Set-Attribute-Register-3?lang=en#reg_aarch64_id_aa64isar3_el1">ID_AA64ISAR3_EL1</a>.TLBIW.

##### ​A2.2.8 Armv8.7 架构
扩展

##### A2.2.8 Armv8.7 架构扩展

Armv8.7 架构扩展是 Armv8.6 的扩展。它新增了强制和可选的架构特性。其中某些特性必须一同实现。若以下所有条件均成立，则该实现即为符合 Armv8.7（Armv8.7 compliant）：

- 它符合 Armv8.6。

- 它包含 Armv8.7 中所有强制的架构特性。

符合 Armv8.7 的实现还可以另外包含 Armv8.7 中定义为可选的任何特性。

所实现的特性必须满足要求某些特性一同实现的约束条件，如各特性描述中所规定的那样。

###### FEAT_AFP，备用浮点行为

FEAT_AFP 允许为指定的浮点指令提供备用行为，包括：

- 可以对输入和输出分别控制将非规格化数清零（flush to zero）的行为。

- 可以采用备用的 NaN 传播规则和默认 NaN 值。

- 某些标量 SIMD 和浮点指令可以配置为保留编号较高的 SIMD 向量元素。

- 浮点异常生成方面的变化。

该特性仅在 AArch64 状态下受支持。

FEAT_AFP 为 <span class="small">OPTIONAL</span>（自 Armv8.6 起）。

在 Armv8.7 实现中，如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_fp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_fp">FEAT_FP</a>，则 FEAT_AFP 已实现。

如果实现了 FEAT_AFP，则 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_fp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_fp">FEAT_FP</a> 已实现。

以下字段标识 FEAT_AFP 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-90-ID-AA64MMFR1-EL1--AArch64-Memory-Model-Feature-Register-1?lang=en#reg_aarch64_id_aa64mmfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-90-ID-AA64MMFR1-EL1--AArch64-Memory-Model-Feature-Register-1?lang=en#reg_aarch64_id_aa64mmfr1_el1">ID_AA64MMFR1_EL1</a>.AFP.

更多信息请参见：

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij">将非规格化数清零</a>。

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-7-NaN-handling-and-the-default-NaN?lang=en#bhbhiehj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-7-NaN-handling-and-the-default-NaN?lang=en#bhbhiehj">NaN 处理与默认 NaN</a>。

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-8-Rounding?lang=en#babdgead" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-8-Rounding?lang=en#babdgead">舍入</a>。

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag">浮点异常与异常陷入</a>。

###### FEAT_EBF16，AArch64 扩展 BFloat16 行为

FEAT_EBF16 支持扩展的 BFloat16 行为（Extended BFloat16 behaviors）。

该特性仅在 AArch64 状态下受支持。

FEAT_EBF16 为 <span class="small">OPTIONAL</span>（自 Armv8.2 起）。

如果实现了 FEAT_EBF16，则 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_bf16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_bf16">FEAT_BF16</a> 已实现。

如果实现了 FEAT_EBF16，则 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_advsimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_advsimd">FEAT_AdvSIMD</a>、<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_fp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_fp">FEAT_FP</a>、<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve">FEAT_SVE</a> 或 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme">FEAT_SME</a> 已实现。

以下各字段标识 FEAT_EBF16 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1">ID_AA64ISAR1_EL1</a>.BF16.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-98-ID-AA64ZFR0-EL1--SVE-Feature-ID-Register-0?lang=en#reg_aarch64_id_aa64zfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-98-ID-AA64ZFR0-EL1--SVE-Feature-ID-Register-0?lang=en#reg_aarch64_id_aa64zfr0_el1">ID_AA64ZFR0_EL1</a>.BF16.

更多信息请参见：

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-6-BFloat16-floating-point-format?lang=en#babidcii" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-6-BFloat16-floating-point-format?lang=en#babidcii">BFloat16 浮点格式</a>。

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4">计算乘积和的指令的浮点行为</a>。

###### FEAT_HCX，对 HCRX_EL2 寄存器的支持

FEAT_HCX 引入了扩展虚拟机监控器配置寄存器（Extended Hypervisor Configuration Register）HCRX_EL2，该寄存器在 HCR_EL2 所提供的控制之外，为虚拟化提供额外的配置控制，包括定义各种操作是否陷入到 EL2。

该特性仅在 AArch64 状态下受支持。

FEAT_HCX 为 <span class="small">OPTIONAL</span>（自 Armv8.6 起）。

在 Armv8.7 实现中，如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_aa64el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_aa64el2">FEAT_AA64EL2</a>，则 FEAT_HCX 已实现。

当实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_aa64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_aa64">FEAT_AA64</a> 和 FEAT_HCX 时，<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_aa64el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_aa64el2">FEAT_AA64EL2</a> 已实现。

以下字段标识 FEAT_HCX 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-90-ID-AA64MMFR1-EL1--AArch64-Memory-Model-Feature-Register-1?lang=en#reg_aarch64_id_aa64mmfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-90-ID-AA64MMFR1-EL1--AArch64-Memory-Model-Feature-Register-1?lang=en#reg_aarch64_id_aa64mmfr1_el1">ID_AA64MMFR1_EL1</a>.HCX.

更多信息请参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-8-Configurable-instruction-controls?lang=en#d1babhdfhd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-8-Configurable-instruction-controls?lang=en#d1babhdfhd">可配置的指令控制</a>。

###### FEAT_LPA2，4KB 和 16KB 转换粒度的更大物理地址

FEAT_LPA2：

- 在使用 4KB 或 16KB 转换粒度时，允许每个转换表基址寄存器使用最大达 52 位的更大 VA 空间。

- 在使用 4KB 或 16KB 转换粒度时，允许转换表描述符和基址寄存器表达最大达 52 位的更大地址。

- 对于 4KB 转换粒度，允许一种 0 级块（level 0 block）大小，其块覆盖 512GB 的地址范围。

- 对于 16KB 转换粒度，允许一种 1 级块（level 1 block）大小，其块覆盖 64GB 的地址范围。

该特性仅在 AArch64 状态下受支持。

FEAT_LPA2 为 <span class="small">OPTIONAL</span>（自 Armv8.6 起）。

如果实现了 FEAT_LPA2，则 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lva">FEAT_LVA</a> 已实现。

以下各字段标识 FEAT_LPA2 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1">ID_AA64MMFR0_EL1</a>.TGran4_2.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1">ID_AA64MMFR0_EL1</a>.TGran16_2.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1">ID_AA64MMFR0_EL1</a>.TGran4.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1">ID_AA64MMFR0_EL1</a>.TGran16.

更多信息请参见：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-6-Implemented-physical-address-size?lang=en#mdsec_implemented_physical_address_size" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-6-Implemented-physical-address-size?lang=en#mdsec_implemented_physical_address_size">已实现的物理地址大小</a>。

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-7-Output-address-size-configuration?lang=en#mdsec_output_address_size_configuration" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-7-Output-address-size-configuration?lang=en#mdsec_output_address_size_configuration">输出地址大小配置</a>。

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-8-Supported-virtual-address-ranges?lang=en#mdsec_supported_virtual_address_ranges" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-8-Supported-virtual-address-ranges?lang=en#mdsec_supported_virtual_address_ranges">支持的虚拟地址范围</a>。

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-9-Input-address-size-configuration?lang=en#mdsec_input_address_size_configuration" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-9-Input-address-size-configuration?lang=en#mdsec_input_address_size_configuration">输入地址大小配置</a>。

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-10-Intermediate-physical-address-size-configuration?lang=en#mdsec_intermediate_physical_address_size_configuration" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-10-Intermediate-physical-address-size-configuration?lang=en#mdsec_intermediate_physical_address_size_configuration">中间物理地址大小配置</a>。

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-8-VMSAv8-64-translation-using-the-4KB-granule?lang=en#mdsec_translation_using_the_4kb_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-8-VMSAv8-64-translation-using-the-4KB-granule?lang=en#mdsec_translation_using_the_4kb_granule">使用 4KB 粒度的转换</a>。

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-9-VMSAv8-64-translation-using-the-16KB-granule?lang=en#mdsec_translation_using_the_16kb_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-9-VMSAv8-64-translation-using-the-16KB-granule?lang=en#mdsec_translation_using_the_16kb_granule">使用 16KB 粒度的转换</a>。

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-3-Translation-table-descriptor-formats/-D8-3-1-VMSAv8-64-descriptor-formats?lang=en#mdsec_table_descriptor_format" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-3-Translation-table-descriptor-formats/-D8-3-1-VMSAv8-64-descriptor-formats?lang=en#mdsec_table_descriptor_format">Table 描述符格式</a>。

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-3-Translation-table-descriptor-formats/-D8-3-1-VMSAv8-64-descriptor-formats?lang=en#mdsec_block_descriptor_and_page_descriptor_formats" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-3-Translation-table-descriptor-formats/-D8-3-1-VMSAv8-64-descriptor-formats?lang=en#mdsec_block_descriptor_and_page_descriptor_formats">Block 描述符和 Page 描述符格式</a>。

###### FEAT_LS64，对无状态结果的 64 字节加载和存储的支持

FEAT_LS64 引入了对无状态结果的单副本原子（single-copy atomic）64 字节加载和存储的支持。更多信息请参见：

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-179-LD64B?lang=en#isa_ld64b" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-179-LD64B?lang=en#isa_ld64b">LD64B</a>。

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-386-ST64B?lang=en#isa_st64b" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-386-ST64B?lang=en#isa_st64b">ST64B</a>。

该特性仅在 AArch64 状态下受支持。

FEAT_LS64 为 <span class="small">OPTIONAL</span>（自 Armv8.6 起）。

以下字段标识 FEAT_LS64 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1">ID_AA64ISAR1_EL1</a>.LS64.

更多信息请参见 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-2-Loads-and-stores/-C3-2-8-Single-copy-atomic-64-byte-load-store?lang=en#cjacafah" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-2-Loads-and-stores/-C3-2-8-Single-copy-atomic-64-byte-load-store?lang=en#cjacafah">单副本原子 64 字节加载/存储</a>。

###### FEAT_LS64_ACCDATA，对带状态结果的 64 字节 EL0 存储的支持

FEAT_LS64_ACCDATA 引入了对带状态结果的单副本原子 64 字节 EL0 存储的支持。更多信息请参见：

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-388-ST64BV0?lang=en#isa_st64bv0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-388-ST64BV0?lang=en#isa_st64bv0">ST64BV0</a>。

- ACCDATA_EL1。

> #### 注
>
> <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-388-ST64BV0?lang=en#isa_st64bv0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-388-ST64BV0?lang=en#isa_st64bv0">ST64BV0</a> 指令所返回的任何状态的含义由提供响应的外围设备定义。

该特性仅在 AArch64 状态下受支持。

FEAT_LS64_ACCDATA 为 <span class="small">OPTIONAL</span>（自 Armv8.6 起）。

如果实现了 FEAT_LS64_ACCDATA，则 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_ls64_v" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_ls64_v">FEAT_LS64_V</a> 已实现。

以下字段标识 FEAT_LS64_ACCDATA 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1">ID_AA64ISAR1_EL1</a>.LS64.

更多信息请参见 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-2-Loads-and-stores/-C3-2-8-Single-copy-atomic-64-byte-load-store?lang=en#cjacafah" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-2-Loads-and-stores/-C3-2-8-Single-copy-atomic-64-byte-load-store?lang=en#cjacafah">单副本原子 64 字节加载/存储</a>。

###### FEAT_LS64_V，对带状态结果的 64 字节存储的支持

FEAT_LS64_V 引入了对带状态结果的单副本原子 64 字节存储的支持。更多信息请参见：

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-387-ST64BV?lang=en#isa_st64bv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-387-ST64BV?lang=en#isa_st64bv">ST64BV</a>。

> #### 注
>
> <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-387-ST64BV?lang=en#isa_st64bv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-387-ST64BV?lang=en#isa_st64bv">ST64BV</a> 指令所返回的任何状态的含义由提供响应的外围设备定义。

该特性仅在 AArch64 状态下受支持。

FEAT_LS64_V 为 <span class="small">OPTIONAL</span>（自 Armv8.6 起）。

如果实现了 FEAT_LS64_V，则 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_ls64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_ls64">FEAT_LS64</a> 已实现。

以下字段标识 FEAT_LS64_V 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1">ID_AA64ISAR1_EL1</a>.LS64.

更多信息请参见 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-2-Loads-and-stores/-C3-2-8-Single-copy-atomic-64-byte-load-store?lang=en#cjacafah" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-2-Loads-and-stores/-C3-2-8-Single-copy-atomic-64-byte-load-store?lang=en#cjacafah">单副本原子 64 字节加载/存储</a>。

###### FEAT_MTE3，MTE 非对称故障处理

FEAT_MTE3 引入了对非对称标记检查故障（Tag Check Fault）处理的支持。

该特性仅在 AArch64 状态下受支持。

FEAT_MTE3 为 <span class="small">OPTIONAL</span>（自 Armv8.5 起）。

在 Armv8.7 实现中，如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_async" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_async">FEAT_MTE_ASYNC</a>，则 FEAT_MTE3 已实现。

如果实现了 FEAT_MTE3，则 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2">FEAT_MTE2</a> 已实现。

以下字段标识 FEAT_MTE3 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-95-ID-AA64PFR1-EL1--AArch64-Processor-Feature-Register-1?lang=en#reg_aarch64_id_aa64pfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-95-ID-AA64PFR1-EL1--AArch64-Processor-Feature-Register-1?lang=en#reg_aarch64_id_aa64pfr1_el1">ID_AA64PFR1_EL1</a>.MTE.

更多信息请参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D10-The-Memory-Tagging-Extension?lang=en#cacjaehe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D10-The-Memory-Tagging-Extension?lang=en#cacjaehe">内存标记扩展（The Memory Tagging Extension）</a>。

###### FEAT_MTE_ASYM_FAULT，内存标记非对称故障

FEAT_MTE_ASYM_FAULT 引入了对非对称 MTE 标记检查故障处理的支持。

该特性仅在 AArch64 状态下受支持。

FEAT_MTE_ASYM_FAULT 为 <span class="small">OPTIONAL</span>。

如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_mte3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_mte3">FEAT_MTE3</a>，则 FEAT_MTE_ASYM_FAULT 已实现。

如果实现了 FEAT_MTE_ASYM_FAULT，则 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_mte3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_mte3">FEAT_MTE3</a> 已实现。

在 Armv8.9 实现中，如果实现了 FEAT_MTE_ASYM_FAULT，则 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_async" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_async">FEAT_MTE_ASYNC</a> 已实现。

以下字段标识 FEAT_MTE_ASYM_FAULT 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-95-ID-AA64PFR1-EL1--AArch64-Processor-Feature-Register-1?lang=en#reg_aarch64_id_aa64pfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-95-ID-AA64PFR1-EL1--AArch64-Processor-Feature-Register-1?lang=en#reg_aarch64_id_aa64pfr1_el1">ID_AA64PFR1_EL1</a>.MTE.

###### FEAT_PAN3，对 SCTLR_ELx.EPAN 的支持

FEAT_PAN3 向 SCTLR_EL1 和 SCTLR_EL2 引入了 EPAN 位，以支持在阶段 1 转换机制中将 Privileged Access Never（PAN）用于指令访问。

该特性仅在 AArch64 状态下受支持。

FEAT_PAN3 为 <span class="small">OPTIONAL</span>（自 Armv8.1 起）。

FEAT_PAN3 自 Armv8.7 起为强制（mandatory）。

如果实现了 FEAT_PAN3，则 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_pan2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_pan2">FEAT_PAN2</a> 已实现。

以下字段标识 FEAT_PAN3 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-90-ID-AA64MMFR1-EL1--AArch64-Memory-Model-Feature-Register-1?lang=en#reg_aarch64_id_aa64mmfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-90-ID-AA64MMFR1-EL1--AArch64-Memory-Model-Feature-Register-1?lang=en#reg_aarch64_id_aa64mmfr1_el1">ID_AA64MMFR1_EL1</a>.PAN.

更多信息请参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-5-Effect-of-PSTATE-on-access-permission?lang=en#mdsec_pstate_pan" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-5-Effect-of-PSTATE-on-access-permission?lang=en#mdsec_pstate_pan">PSTATE PAN</a>。

###### FEAT_PMUv3p7，Armv8.7 PMU 扩展

FEAT_PMUv3p7 向性能监视扩展（Performance Monitors Extension）引入了以下内容：

- 当事件计数器发生无符号溢出（unsigned overflow）时，可以冻结 PMU 计数器。

- 可以禁止事件计数器对 EL3 的事件进行计数，而不影响安全（Secure）状态下的其他异常级别。

- 可以禁止周期计数器对 EL3 的周期进行计数，而不影响安全状态下的其他异常级别。

该特性在 AArch64 和 AArch32 两种状态下均受支持。

FEAT_PMUv3p7 为 <span class="small">OPTIONAL</span>（自 Armv8.6 起）。

在 Armv8.7 实现中，如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3">FEAT_PMUv3</a>，则 FEAT_PMUv3p7 已实现。

如果实现了 FEAT_PMUv3p7，则 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_pmuv3p5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_pmuv3p5">FEAT_PMUv3p5</a> 已实现。

以下各字段标识 FEAT_PMUv3p7 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-81-ID-AA64DFR0-EL1--AArch64-Debug-Feature-Register-0?lang=en#reg_aarch64_id_aa64dfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-81-ID-AA64DFR0-EL1--AArch64-Debug-Feature-Register-0?lang=en#reg_aarch64_id_aa64dfr0_el1">ID_AA64DFR0_EL1</a>.PMUVer.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-100-ID-DFR0-EL1--AArch32-Debug-Feature-Register-0?lang=en#reg_aarch64_id_dfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-100-ID-DFR0-EL1--AArch32-Debug-Feature-Register-0?lang=en#reg_aarch64_id_dfr0_el1">ID_DFR0_EL1</a>.PerfMon.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-84-ID-DFR0--Debug-Feature-Register-0?lang=en#reg_aarch32_id_dfr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-84-ID-DFR0--Debug-Feature-Register-0?lang=en#reg_aarch32_id_dfr0">ID_DFR0</a>.PerfMon.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-24-EDDFR--External-Debug-Feature-Register?lang=en#reg_ext_eddfr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-24-EDDFR--External-Debug-Feature-Register?lang=en#reg_ext_eddfr">EDDFR</a>.PMUVer.

- PMCFGR.FZO。

更多信息请参见：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-5-Controlling-the-PMU-counters?lang=en#cihidfee" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-5-Controlling-the-PMU-counters?lang=en#cihidfee">PMU 计数器的控制</a>。

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-5-Controlling-the-PMU-counters/-D13-5-2-Freezing-PMU-counters?lang=en#cacfaaii" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-5-Controlling-the-PMU-counters/-D13-5-2-Freezing-PMU-counters?lang=en#cacfaaii">冻结 PMU 计数器</a>。

###### FEAT_RPRES，FRECPE 和 FRSQRTE 精度的提高

FEAT_RPRES 允许将单精度浮点倒数估计和倒数平方根估计的精度从 8 位尾数提高到 12 位尾数。

该特性仅在 AArch64 状态下受支持。

FEAT_RPRES 为 <span class="small">OPTIONAL</span>（自 Armv8.6 起）。

如果实现了 FEAT_RPRES，则 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_afp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_afp">FEAT_AFP</a> 已实现。

以下字段标识 FEAT_RPRES 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-87-ID-AA64ISAR2-EL1--AArch64-Instruction-Set-Attribute-Register-2?lang=en#reg_aarch64_id_aa64isar2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-87-ID-AA64ISAR2-EL1--AArch64-Instruction-Set-Attribute-Register-2?lang=en#reg_aarch64_id_aa64isar2_el1">ID_AA64ISAR2_EL1</a>.RPRES.

更多信息请参见 `RecipEstimate()` 和 `RecipSqrtEstimate()`。

###### FEAT_SPE_FnE，统计剖析反相事件过滤器

FEAT_SPE_FnE 提供按照被采样的<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-6-Events-packet?lang=en#packet_spe_events_packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-6-Events-packet?lang=en#packet_spe_events_packet">事件包（Events packet）</a>中各位的反相值过滤采样记录的能力。

该特性仅在 AArch64 状态下受支持。

FEAT_SPE_FnE 为 <span class="small">OPTIONAL</span>。

如果实现了 FEAT_SPE_FnE，则 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_spev1p2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_spev1p2">FEAT_SPEv1p2</a> 已实现。

如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_spev1p2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_spev1p2">FEAT_SPEv1p2</a>，则 FEAT_SPE_FnE 已实现。

以下字段标识 FEAT_SPE_FnE 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-14-PMSIDR-EL1--Sampling-Profiling-ID-Register?lang=en#reg_aarch64_pmsidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-14-PMSIDR-EL1--Sampling-Profiling-ID-Register?lang=en#reg_aarch64_pmsidr_el1">PMSIDR_EL1</a>.FnE.

更多信息请参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-5-Filtering-sample-records?lang=en#chdbdddi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-5-Filtering-sample-records?lang=en#chdbdddi">过滤采样记录</a>。

###### FEAT_SPE_PBT，统计剖析的前一个分支目标

FEAT_SPE_PBT 支持生成一个包，该包提供前一个发生跳转的分支（previous taken branch）的目标地址。

该特性仅在 AArch64 状态下受支持。

FEAT_SPE_PBT 为 <span class="small">OPTIONAL</span>。

如果实现了 FEAT_SPE_PBT，则 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_spev1p2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_spev1p2">FEAT_SPEv1p2</a> 已实现。

以下字段标识 FEAT_SPE_PBT 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-14-PMSIDR-EL1--Sampling-Profiling-ID-Register?lang=en#reg_aarch64_pmsidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-14-PMSIDR-EL1--Sampling-Profiling-ID-Register?lang=en#reg_aarch64_pmsidr_el1">PMSIDR_EL1</a>.PBT.

更多信息请参见：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-3-Additional-information-for-each-profiled-branch-or-exception-return?lang=en#babghcjh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-3-Additional-information-for-each-profiled-branch-or-exception-return?lang=en#babghcjh">前一个分支目标</a>。

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-1-Address-packet?lang=en#packet_spe_address_packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-1-Address-packet?lang=en#packet_spe_address_packet">地址包（Address packet）</a>。

###### FEAT_SPEv1p2，统计剖析扩展版本 1.2

FEAT_SPEv1p2 向统计剖析扩展（Statistical Profiling Extension）引入了以下内容：

- 在发生 SPE 缓冲区管理事件之后冻结 PMU 事件计数器的控制。

- 一种丢弃模式，允许丢弃所有 SPE 数据而不是将其写入内存。

该特性仅在 AArch64 状态下受支持。

FEAT_SPEv1p2 为 <span class="small">OPTIONAL</span>（自 Armv8.6 起）。

在 Armv8.7 实现中，如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_spe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_spe">FEAT_SPE</a>，则 FEAT_SPEv1p2 已实现。

如果实现了 FEAT_SPEv1p2，则 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_spev1p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_spev1p1">FEAT_SPEv1p1</a> 已实现。

以下字段标识 FEAT_SPEv1p2 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-81-ID-AA64DFR0-EL1--AArch64-Debug-Feature-Register-0?lang=en#reg_aarch64_id_aa64dfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-81-ID-AA64DFR0-EL1--AArch64-Debug-Feature-Register-0?lang=en#reg_aarch64_id_aa64dfr0_el1">ID_AA64DFR0_EL1</a>.PMSVer.

更多信息请参见：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-5-Controlling-the-PMU-counters/-D13-5-2-Freezing-PMU-counters?lang=en#cacfaaii" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-5-Controlling-the-PMU-counters/-D13-5-2-Freezing-PMU-counters?lang=en#cacfaaii">冻结 PMU 计数器</a>。

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-5-Filtering-sample-records/-D17-5-5-Discard-mode?lang=en#discard_mode" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-5-Filtering-sample-records/-D17-5-5-Discard-mode?lang=en#discard_mode">丢弃模式</a>。

###### FEAT_WFxT，带超时的 WFE 和 WFI 指令

FEAT_WFxT 引入了 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-508-WFET?lang=en#isa_wfet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-508-WFET?lang=en#isa_wfet">WFET</a> 和 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-510-WFIT?lang=en#isa_wfit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-510-WFIT?lang=en#isa_wfit">WFIT</a>。这些指令支持生成本地超时事件，当 CNTVCT_EL0 中的虚拟计数首次等于或超过该指令所提供的值时，该事件将作为 PE 的唤醒事件。

这些指令仅添加到 A64 指令集中。

FEAT_WFxT 为 <span class="small">OPTIONAL</span>（自 Armv8.6 起）。

FEAT_WFxT 自 Armv8.7 起为强制（mandatory）。

以下字段标识 FEAT_WFxT 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-87-ID-AA64ISAR2-EL1--AArch64-Instruction-Set-Attribute-Register-2?lang=en#reg_aarch64_id_aa64isar2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-87-ID-AA64ISAR2-EL1--AArch64-Instruction-Set-Attribute-Register-2?lang=en#reg_aarch64_id_aa64isar2_el1">ID_AA64ISAR2_EL1</a>.WFxT.

更多信息请参见：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state/-D1-7-1-Wait-for-Event?lang=en#beijhbbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state/-D1-7-1-Wait-for-Event?lang=en#beijhbbd">Wait for Event</a>。

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state/-D1-7-2-Wait-for-Interrupt-mechanism?lang=en#beijbejd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state/-D1-7-2-Wait-for-Interrupt-mechanism?lang=en#beijbejd">Wait for Interrupt 机制</a>。

###### FEAT_XS，XS 属性

FEAT_XS 引入了内存的 XS 属性，用于指示一次访问可能需要很长时间才能完成。该特性提供了 DSB 指令和 TLB 维护指令的变体，其完成不依赖于带 XS 属性的内存访问的完成。

FEAT_XS 新增：

- 一种为内存定义 XS 属性的机制。

- AArch64 DSB 指令的可选 nXS 变体，以及每条 AArch64 TLBI 指令的 <span class="small">OPTIONAL</span> nXS 限定符，用于处理带 XS 属性的内存访问。

- HCRX_EL2.FGTnXS 位，用于决定 HFGITR_EL2 中针对带 nXS 限定符的 TLB 维护指令的细粒度陷入行为。

- HCRX_EL2.FnXS 位，用于决定既有 TLB 维护指令相对于 XS 属性的行为。

该特性仅在 AArch64 状态下受支持，但 XS 属性也会影响 AArch32 状态下的执行。

FEAT_XS 为 <span class="small">OPTIONAL</span>（自 Armv8.6 起）。

FEAT_XS 自 Armv8.7 起为强制（mandatory）。

以下字段标识 FEAT_XS 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1">ID_AA64ISAR1_EL1</a>.XS.

更多信息请参见：

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-9-Data-Synchronization-Barrier?lang=en#beicefjh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-9-Data-Synchronization-Barrier?lang=en#beicefjh">数据同步屏障（DSB）</a>。

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-12-The-effects-of-disabling-an-address-translation-stage?lang=en#mdsec_behavior_when_stage_1_address_translation_is_disabled" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-12-The-effects-of-disabling-an-address-translation-stage?lang=en#mdsec_behavior_when_stage_1_address_translation_is_disabled">禁用阶段 1 地址转换时的行为</a>。

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-3-Translation-table-descriptor-formats/-D8-3-1-VMSAv8-64-descriptor-formats?lang=en#mdsec_block_descriptor_and_page_descriptor_formats" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-3-Translation-table-descriptor-formats/-D8-3-1-VMSAv8-64-descriptor-formats?lang=en#mdsec_block_descriptor_and_page_descriptor_formats">Block 描述符和 Page 描述符格式</a>。

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-1-Stage-1-memory-type-and-Cacheability-attributes?lang=en#mdsec_stage_1_memory_type_and_cacheability_attributes" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-1-Stage-1-memory-type-and-Cacheability-attributes?lang=en#mdsec_stage_1_memory_type_and_cacheability_attributes">阶段 1 内存类型与可缓存性属性</a>。

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-4-XS-attribute-modifier?lang=en#mdsec_xs_attribute_modifier" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-4-XS-attribute-modifier?lang=en#mdsec_xs_attribute_modifier">XS 属性修饰符</a>。

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-1-Overview-of-memory-region-attributes-for-stage-1-translations?lang=en#chddhfig" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-1-Overview-of-memory-region-attributes-for-stage-1-translations?lang=en#chddhfig">阶段 1 转换的内存区域属性概述</a>。

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-9-TLB-maintenance-requirements/-G5-9-1-General-TLB-maintenance-requirements?lang=en#beijigcg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-9-TLB-maintenance-requirements/-G5-9-1-General-TLB-maintenance-requirements?lang=en#beijigcg">TLB 维护指令的次序与完成</a>。

###### A2.2.8.1 后续版本中加入 Armv8.7 扩展的特性

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_cssc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_cssc">FEAT_CSSC</a>。

<!-- -->

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_haft" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_haft">FEAT_HAFT</a>。

<!-- -->

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte4">FEAT_MTE4</a>。

<!-- -->

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_perm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_perm">FEAT_MTE_PERM</a>。

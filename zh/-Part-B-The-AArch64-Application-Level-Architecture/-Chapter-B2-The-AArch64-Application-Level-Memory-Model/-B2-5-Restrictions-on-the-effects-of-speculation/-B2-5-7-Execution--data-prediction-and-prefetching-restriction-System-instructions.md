##### ​B2.5.7 执行、数据预测与预取
限制系统指令

##### B2.5.7 执行、数据预测与预取限制系统指令

当 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_specres" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_specres">FEAT_SPECRES</a> 单独实现或与 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_specres2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_specres2">FEAT_SPECRES2</a> 一同实现时，<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-6-A64-System-instructions-for-prediction-restriction?lang=en#aarch64_operations_prediction_restriction" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-6-A64-System-instructions-for-prediction-restriction?lang=en#aarch64_operations_prediction_restriction">用于预测限制的 A64 系统指令</a> 中列出的系统指令可防止基于从特定执行上下文（execution context，CTX）内较早执行中收集的信息所作的预测，影响该 CTX 内随后的推测执行，前提是这种推测执行可观察程度达到能够通过侧信道（side-channel）被观察到。

特定 CTX 所使用的预测限制系统指令适用于：

- 所有预测执行地址的控制流预测资源。

- 数据值预测。

- 缓存分配预测。

对于这些系统指令，CTX 由以下要素定义：

- 安全状态（Security state）。

- 异常级别（Exception level）。

- 在 EL1 执行时，若当前安全状态下实现了 EL2 并启用了 EL2，则包括 VMID。

- 在 EL0 执行时，包括使用的是 EL1&0 转换机制（translation regime）还是 EL2&0 转换机制。

- 在使用 EL1&0 转换机制的情况下于 EL0 执行时，包括 ASID，并且若当前安全状态下实现了 EL2 并启用了 EL2，则还包括 VMID。

- 在使用 EL2&0 转换机制的情况下于 EL0 执行时，包括 ASID。

> #### 注
>
> - 数据值预测适用于所有使用某种形式的训练（training）来推测数据值以作为执行一部分的预测资源。
>
> - 缓存分配适用于执行中的 PE 所使用的所有指令缓存和数据缓存，以及适用于所提供上下文的 TLB 预取硬件。

上下文信息作为寄存器参数传递，并受以下限制：

- 在 EL0 执行系统指令仅适用于当前硬件定义的上下文。

- 在 EL1 执行系统指令仅适用于当前 VMID 和安全状态，不适用于 EL2 或 EL3。

- 在 EL2 执行系统指令只能适用于当前安全状态，不适用于 EL3。

如果系统指令被指定应用于未实现的安全状态与异常级别的组合，或应用于高于执行该系统指令所处异常级别的异常级别，则该系统指令将被视为 `NOP`。

当该系统指令完成并同步后，对于受影响的上下文，受限类型的任何预测都不会受到该系统指令之前的程序执行的影响（以可通过使用任何侧信道观察到的方式）。

> #### 注
>
> - 只要实现满足了针对完成所描述的行为，预测限制系统指令并不要求使预测结构失效。
>
> - 预测限制系统指令允许使比所提供执行上下文所定义的更多的预测信息失效。

在这些系统指令之后，若执行一个覆盖执行原指令的同一 PE 上读写两种行为的 DSB，则可保证这些系统指令已完成。随后需要一个上下文同步事件（Context synchronization event）来确保指令完成的效应已同步到当前执行。

在 AArch64 状态下，EL0 对这些系统指令的访问由以下控制：

- 当 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">有效值</a>（Effective value）为 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} 不为 {1, 1} 时，由 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1">SCTLR_EL1</a>.EnRCTX 控制。

- 当 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">有效值</a>为 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} 为 {1, 1} 时，由 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2">SCTLR_EL2</a>.EnRCTX 控制。

> #### 注
>
> 如果 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.EEL2 发生变化，为了从安全 EL1 和安全 EL0 的表项中移除所有 VMID 标记，应当对以下情况使每个预测资源失效：
>
> - 安全 EL0 的所有 ASID 和 VMID 值。
>
> - 安全 EL1 的所有 VMID 值。

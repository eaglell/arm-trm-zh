##### ​B2.5.4 Armv8.5 起对推测效应
的限制

##### B2.5.4 Armv8.5 起对推测效应的限制

> #### 注
>
> 如果 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.EEL2 发生变化，为了从安全 EL1 和安全 EL0 的表项中移除所有 VMID 标记，软件应当对以下情况使每个预测资源失效：
>
> - 安全 EL0 的所有 ASID 和 VMID 值。
>
> - 安全 EL1 的所有 VMID 值。

一些附加的架构特性引入了进一步的推测限制，如下所述。

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_csv3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_csv3">FEAT_CSV3</a> 引入了以下限制：

- 在推测下访问数据时，若给定 PE 的当前状态下该数据是不可访问的，则该访问不能以某种方式改变架构状态或微架构状态，使得架构执行的代码能够通过诸如测量代码执行时序之类的手段恢复该不可访问数据的值。此限制适用于导致数据不可访问的以下任何情形：

  - 从带有权限错误（Permission fault）或域错误（Domain fault）的位置读取。
  - 直接从架构上不可读的系统寄存器或专用寄存器（Special-purpose register）读取。
  - 从因更特权异常级别所配置的陷入（trap）而不可访问的 SIMD&FP 寄存器、SVE 寄存器或 SME 寄存器读取。
  - 间接从包含指针认证密钥（Pointer Authentication Key）的系统寄存器读取，且对应的指针认证指令已被禁用。

  > #### 注
  >
  > PE 的当前状态定义为：硬件尝试访问数据时所处异常级别、所有专用寄存器的值以及所有系统寄存器的值，该访问可能发生在推测执行路径上。若发生在推测执行路径上，硬件必须遵守推测路径上发生的任何 PE 状态变化，遵守与在非推测路径上执行时相同的规则。注意，推测路径上的指令序列可能与非推测路径上出现的指令序列不同，因为硬件控制流预测可能导致两个序列存在差异。

  > #### 注
  >
  > 以下是使用不可访问数据可能导致恢复该不可访问数据值的一些示例：
  >
  > - 构成地址、生成条件码，或生成供推测序列中使用的 SVE 谓词值。
  > - 构成供推测序列中比较并分支（compare-and-branch）、测试并分支（test-and-branch）或比较并交换（compare-and-swap）指令进行比较所用的寄存器值。注意，这是为了覆盖不使用条件码来决定其结果的条件指令。
  > - 通过预测机制，例如缓存预取（Cache Prefetch）或数据值（Data Value）预测。
  > - 作为推测序列中某条指令的输入，且该指令的执行时序依赖于该数据值。
  > - 构成或影响统计剖析单元（Statistical Profiling Unit）或跟踪单元所记录的值。

  > #### 注
  >
  > 允许由加载或寄存器读取产生零值，并由推测序列中位于该加载之后的指令消费该零值，即使零值与非零值相比会导致不同的执行时序。

  > #### 注
  >
  > 由于推测的效应在架构上不可见，此限制要求任何推测的效应都不能产生会向本来无法确定这些值的特权级别泄露内存位置、系统寄存器或专用寄存器之值的侧信道。

- 在推测下因带 NoTagAccess 错误的标签检查访问或对未标记（Untagged）内存的标签检查访问而加载的分配标签值，不能影响引起该标签检查访问的指令或推测序列中其他指令的执行。

<!-- -->

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2">FEAT_CSV2</a>、<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_1p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_1p1">FEAT_CSV2_1p1</a>、<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_1p2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_1p2">FEAT_CSV2_1p2</a>、<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_2">FEAT_CSV2_2</a> 和 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_3">FEAT_CSV2_3</a> 引入了一系列附加限制。

如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2">FEAT_CSV2</a>：

- 在一个硬件定义的上下文（context1）中运行的代码，不能因以下任何资源的行为而<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-5-Restrictions-on-the-effects-of-speculation/-B2-5-2-Definition-of-exploitative-control-of-speculative-execution?lang=en#chddaddcf8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-5-Restrictions-on-the-effects-of-speculation/-B2-5-2-Definition-of-exploitative-control-of-speculative-execution?lang=en#chddaddcf8">利用性控制</a>（exploitatively control）或向其<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-5-Restrictions-on-the-effects-of-speculation/-B2-5-3-Definition-of-predictive-leakage-to-speculative-execution?lang=en#chdcajfaj0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-5-Restrictions-on-the-effects-of-speculation/-B2-5-3-Definition-of-predictive-leakage-to-speculative-execution?lang=en#chdcajfaj0">预测性泄露</a>（predictively leak）到在不同硬件定义的上下文（context2）中运行的代码的推测执行：

  - 基于 context1 中所使用的分支目标的分支目标预测。

    - 这同时适用于直接分支和间接分支，包括返回指令，但不包括对条件分支方向的预测。

  - 基于 context1 中所使用的分支类型的分支类型预测，即当硬件将某一给定类型的分支预测为另一种类型的分支，且该分支类型被用于利用性控制 context2 内间接分支的目标预测时。*分支类型*（Branch type）用于区分以下几种：

    - 非分支、直接分支、间接分支，以及带链接分支（branch and link，即调用）。

  - 基于 context1 中执行所得数据值的数据值（Data Value）预测。

    > #### 注
    >
    > 来自 context1 的 `PSTATE.{N, Z, C, V}` 值在此目的下不被视为数据值。

  - 因 context1 中的执行而产生的基于虚拟地址的缓存预取（Cache Prefetch）预测，这些预测基于来自内存的数据值，或导致对这些数据值的解引用。

  - 基于 context1 中所使用地址的地址（Address）预测。

    - 这包括任何形式的内存消歧（memory disambiguation）预测或基于部分地址匹配的数据转发。

  - 除分支、数据值、缓存预取预测或地址预测之外的任何其他预测机制。

  在此定义中，硬件定义的上下文由以下要素确定：

  - 异常级别（Exception level）。

  - 安全状态（Security state）。

  - 在 EL1 执行时，若当前安全状态下实现了 EL2 并启用了 EL2，则包括 VMID。

  - 在 EL0 执行时，包括使用的是 EL1&0 转换机制（translation regime）还是 EL2&0 转换机制。

  - 在 EL0 执行且使用 EL1&0 转换机制时，包括*地址空间标识符*（<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-16-Translation-Lookaside-Buffers/-D8-16-3-Use-of-ASIDs-and-VMIDs-to-reduce-TLB-maintenance-requirements?lang=en#chdbhjggd8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-16-Translation-Lookaside-Buffers/-D8-16-3-Use-of-ASIDs-and-VMIDs-to-reduce-TLB-maintenance-requirements?lang=en#chdbhjggd8">ASID</a>），并且若当前安全状态下实现了 EL2 并启用了 EL2，则还包括 VMID。

  - 在 EL0 执行且使用 EL2&0 转换机制时，包括 ASID。

  <!-- -->

  如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_2">FEAT_CSV2_2</a>，那么 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#scxtnum_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#scxtnum_elx">SCXTNUM_ELx</a> 也是硬件定义上下文的一部分。

  对于由非特权内存访问指令产生的非特权访问，与非特权访问的数据地址和数据值相关联的硬件定义上下文，按照该访问由在 EL0 执行的指令所产生来确定。

如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_1p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_1p1">FEAT_CSV2_1p1</a> 或 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_3">FEAT_CSV2_3</a>，在一个硬件定义的上下文（context1）中运行的代码，不能因任何基于 context1 中所使用的分支历史（branch history）的预测机制的行为，而<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-5-Restrictions-on-the-effects-of-speculation/-B2-5-2-Definition-of-exploitative-control-of-speculative-execution?lang=en#chddaddcf8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-5-Restrictions-on-the-effects-of-speculation/-B2-5-2-Definition-of-exploitative-control-of-speculative-execution?lang=en#chddaddcf8">利用性控制</a>或向其<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-5-Restrictions-on-the-effects-of-speculation/-B2-5-3-Definition-of-predictive-leakage-to-speculative-execution?lang=en#chdcajfaj0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-5-Restrictions-on-the-effects-of-speculation/-B2-5-3-Definition-of-predictive-leakage-to-speculative-execution?lang=en#chdcajfaj0">预测性泄露</a>到在不同硬件定义的上下文（context2）中运行的代码的推测执行。

如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_1p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_1p1">FEAT_CSV2_1p1</a>，从某一指令地址训练（train）得到的分支或数据值，不能<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-5-Restrictions-on-the-effects-of-speculation/-B2-5-2-Definition-of-exploitative-control-of-speculative-execution?lang=en#chddaddcf8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-5-Restrictions-on-the-effects-of-speculation/-B2-5-2-Definition-of-exploitative-control-of-speculative-execution?lang=en#chddaddcf8">利用性控制</a>或向其<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-5-Restrictions-on-the-effects-of-speculation/-B2-5-3-Definition-of-predictive-leakage-to-speculative-execution?lang=en#chdcajfaj0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-5-Restrictions-on-the-effects-of-speculation/-B2-5-3-Definition-of-predictive-leakage-to-speculative-execution?lang=en#chdcajfaj0">预测性泄露</a>到来自不同地址的代码的推测执行。

如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_1p2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_csv2_1p2">FEAT_CSV2_1p2</a>，则实现了 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#scxtnum_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#scxtnum_elx">SCXTNUM_ELx</a> 寄存器，但它不属于硬件定义上下文的一部分。

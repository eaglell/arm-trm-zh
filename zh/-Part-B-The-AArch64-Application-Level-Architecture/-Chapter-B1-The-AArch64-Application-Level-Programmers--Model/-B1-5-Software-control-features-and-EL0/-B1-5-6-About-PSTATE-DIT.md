##### ​B1.5.6 关于 PSTATE.DIT

##### B1.5.6 关于 PSTATE.DIT

数据无关时间代码序列（data-independent-time sequence of code）是指从 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.DIT 的有效值从 0 变为 1 之后执行的第一条指令开始，到 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.DIT 的有效值从 1 变为 0 之前执行的最后一条指令为止（含首尾）所执行的指令序列。在 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.DIT 有效值从 0 变为 1 到其有效值从 1 变为 0 之间推测执行的指令，也被视为该数据无关时间代码序列的一部分。

数据无关时间资源（data-independent-time resource）是指以下任意一项：

- 零寄存器（WZR 或 XZR）以外的通用寄存器。

- 栈指针（Stack Pointer）寄存器。

- SIMD&FP 寄存器。

- 若实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve">FEAT_SVE</a> 或 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme">FEAT_SME</a>，SVE 可伸缩向量寄存器。

- 若实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve">FEAT_SVE</a> 或 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme">FEAT_SME</a>，SVE 可伸缩谓词寄存器。

- 若实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme">FEAT_SME</a>，ZA 寄存器。

- 若实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a>，ZT0 寄存器。

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#spsr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#spsr_elx">SPSR_ELx</a>.{N, Z, C, V}。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.{N, Z, C, V}。

<!-- -->

<!-- -->

> #### 注
>
> <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.{N, Z, C, V} 与 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#spsr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#spsr_elx">SPSR_ELx</a>.{N, Z, C, V} 各被视为单一的数据无关时间资源。

数据无关时间指令（data-independent-time instruction）是指被要求遵守本节所述数据无关时序行为的指令。

数据无关时间值（data-independent-time value）是指以下任意一项：

- 由数据无关时间指令（I1）的显式内存读取效果（Explicit Memory Read Effect）从内存读取的任意给定值（V），该指令在某个数据无关时间代码序列（C）内执行，且 V 未被任何其他满足下列任一条件的指令（I2）所消费：

  - I2 不是数据无关时间指令。

  - I2 未在 C 中执行。

  - V 被用于构成 I2 产生的内存效果（Memory Effect）的地址或逻辑地址标签（Logical Address Tag）。

  - 若 I2 是 SVE 指令（无论是否启用流模式），V 被用作 I2 的控制谓词（Governing predicate）操作数。

  - 若 I2 是 SME 指令，V 被用作 I2 的控制谓词操作数、切片索引寄存器（slice index register）或向量选择寄存器（vector select register）。

  <!-- -->

- 由在数据无关时间代码序列（C）内执行的数据无关时间指令（I1）写入某个数据无关时间资源的任意给定值（V），且 V 未被任何其他满足下列任一条件的指令（I2）所消费：

  - I2 不是数据无关时间指令。

  - I2 未在 C 中执行。

  - V 被用于构成 I2 产生的内存效果的地址或逻辑地址标签。

  - 若 I2 是 SVE 指令（无论是否启用流模式），V 被用作 I2 的控制谓词操作数。

  - 若 I2 是 SME 指令，V 被用作 I2 的控制谓词操作数、切片索引寄存器或向量选择寄存器。

  <!-- -->

- 由在数据无关时间代码序列（C）内执行的数据无关时间指令（I1）从某个数据无关时间资源读取的任意给定值（V），且下列条件均不成立：

  - V 由另一条指令（I0）产生，且满足下列任一条件：

    - I0 不是数据无关时间指令。

    - I0 未在 C 中执行。

  - V 被用于构成 I1 产生的内存效果的地址或逻辑地址标签。

  - V 未被任何其他满足下列任一条件的指令（I2）所消费：

    - I2 不是数据无关时间指令。

    - I2 未在 C 中执行。

    - V 被用于构成 I2 产生的内存效果的地址或逻辑地址标签。

    - 若 I2 是 SVE 指令（无论是否启用流模式），V 被用作 I2 的控制谓词操作数。

    - 若 I2 是 SME 指令，V 被用作 I2 的控制谓词操作数、切片索引寄存器或向量选择寄存器。

    <!-- -->

  <!-- -->

  <!-- -->

- 由数据无关时间指令（I1）的显式内存写入效果（Explicit Memory Write Effect）写入内存的任意给定值（V），该指令在某个数据无关时间代码序列（C）内执行，且下列条件均不成立：

  - V 由另一条指令（I0）产生，且满足下列任一条件：

    - I0 不是数据无关时间指令。

    - I0 未在 C 中执行。

  - V 被用于构成 I1 产生的内存效果的地址或逻辑地址标签。

  - V 来源于零寄存器。

  - V 未被任何其他满足下列任一条件的指令（I2）所消费：

    - I2 不是数据无关时间指令。

    - I2 未在 C 中执行。

    - V 被用于构成 I2 产生的内存效果的地址或逻辑地址标签。

    - 若 I2 是 SVE 指令（无论是否启用流模式），V 被用作 I2 的控制谓词操作数。

    - 若 I2 是 SME 指令，V 被用作 I2 的控制谓词操作数、切片索引寄存器或向量选择寄存器。

    <!-- -->

  <!-- -->

  <!-- -->

- 执行数据无关时间代码序列导致从某个位置（Location，L）推测读取自内存的任意给定值（V），且该数据无关时间代码序列未显式读取 L。这方面的示例包括：

  - 在读取显式内存读取效果所需的字节时，从内存额外读取的字节。

  - 硬件生成的预取。

  - 预取内存指令。

给定数据无关时间代码序列的执行时间必须与所有数据无关时间值无关。

在数据无关时间代码序列内执行的数据无关时间指令（I1）的执行时间必须与 I1 消费或产生的所有数据无关时间值无关。

对从数据无关时间代码序列内取的异步异常进行响应的时间必须与所有数据无关时间值无关。

数据无关时间代码序列（C1）的执行不得在 PE 的微架构状态（microarchitectural state）中造成不可逆的改变，从而使得在 C1 之后执行的代码序列（C2）能够确定 C1 执行期间访问的任何数据无关时间值。就本要求而言，由显式内存写入效果写入并被保存在缓存中的数据无关时间值不被视为微架构状态的不可逆改变。

数据无关时间代码序列（C1）的执行不得以使 C1 之后执行的代码序列（C2）能够确定 C1 执行期间访问的任何数据无关时间值的方式改变 PMU 计数器的状态。

> #### 注
>
> 在架构上只要求指令读取或写入某个数据无关时间资源的一个子集的情形下，就上述要求而言，视为整个数据无关时间资源都已被读取或写入。

> #### 注
>
> 如果数据无关时间值是从外设读取或写入到外设的，架构不保证数据无关时间代码序列的执行时间与这些数据无关时间值无关。

> #### 注
>
> 将一个值归类为数据无关时间值（因其由显式内存读取效果从某个内存位置（L）读取，或由显式内存写入效果写入 L），是基于在数据无关时间代码序列内执行的数据无关时间指令所产生的特定效果（Effect）。L 中保存的值本身不被视为数据无关时间值。因此，如果对 L 的访问属于以下任一情形，则数据无关时间代码序列的执行时间有可能随 L 中保存的值而变化：
>
> - 在数据无关时间代码序列之外，无论是架构上的访问还是推测性访问。
>
> - 在数据无关时间代码序列之内，但不是作为数据无关时间值访问。

> #### 注
>
> - 指令描述中的操作信息（Operational information）一节指示该指令是否为数据无关时间指令。如果指令描述的操作信息一节未提及 data-independent-time，或者该节不存在，则该指令不是数据无关时间指令。
>
> - 对数据无关时间值使用值预测（value prediction），与执行时间不敏感于所加载数据值的要求不兼容。
>
> - Arm 建议无论指令是否在数据无关时间代码序列中执行，<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_pauth" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_pauth">FEAT_PAuth</a> 指令的时序都不依赖于指针认证所使用的密钥值。
>
> - 架构对在数据无关时间代码序列之外执行的任何指令的时序特性不作任何陈述。不过，在许多情形下，这些指令的时序很可能与数据无关。
>
> - 对于 SVE 和 SME 的谓词化指令，使用不反映所操作数据值的控制谓词（Governing predicate）是程序员的责任。

在 AArch64 状态下，相应的 DIT 位被添加到 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a> 中；在 AArch32 状态下，相应的 DIT 位被添加到 <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-34-CPSR--Current-Program-Status-Register?lang=en#reg_aarch32_cpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-34-CPSR--Current-Program-Status-Register?lang=en#reg_aarch32_cpsr">CPSR</a> 中。

对于从 AArch64 状态取到 AArch64 状态的异常，<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.DIT 会被复制到 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#spsr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#spsr_elx">SPSR_ELx</a>.DIT。

对于从 AArch32 状态取到 AArch64 状态的异常，<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-34-CPSR--Current-Program-Status-Register?lang=en#reg_aarch32_cpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-34-CPSR--Current-Program-Status-Register?lang=en#reg_aarch32_cpsr">CPSR</a>.DIT 会被复制到 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#spsr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#spsr_elx">SPSR_ELx</a>.DIT。

在从 AArch64 状态异常返回（exception return）时：

- 当目标异常级别处于 AArch64 状态时，<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#spsr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#spsr_elx">SPSR_ELx</a>.DIT 被复制到 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.DIT。

- 当目标异常级别处于 AArch32 状态时，<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#spsr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#spsr_elx">SPSR_ELx</a>.DIT 被复制到 <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-34-CPSR--Current-Program-Status-Register?lang=en#reg_aarch32_cpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-34-CPSR--Current-Program-Status-Register?lang=en#reg_aarch32_cpsr">CPSR</a>.DIT。

<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.DIT 可以在所有异常级别写入和读取。

> #### 注
>
> - 进入调试状态（Debug state）时，<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.DIT 保持不变。
>
> - 不保证 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.DIT 在调试状态下有任何效果。
>
> - 建议软件确保在寄存器中保存秘密数据期间不执行任何间接分支。
>
> - 建议软件确保在寄存器中保存秘密数据期间，没有任何直接分支以非常量时间（non-constant-time）代码为目标。

###### B1.5.6.1 数据无关时间覆盖（Data Independent Timing override）

本节的所有陈述都要求实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_fdit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_fdit">FEAT_FDIT</a>。

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_fdit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_fdit">FEAT_FDIT</a> 允许较高的异常级别在较低的异常级别强制实施数据无关时序行为。

除直接读取，或为了在取异常时复制到 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#spsr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#spsr_elx">SPSR_ELx</a>.DIT 而进行的间接读取之外，对于所有其他目的，<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.DIT 的有效值在下列任一条件成立时为 1：

- 执行处于 EL0，且下列任一条件为真：

  – <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-176-SCTLR2-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-176-SCTLR2-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr2_el1">SCTLR2_EL1</a>.FDIT 的有效值为 1。

  – <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-178-SCTLR2-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-178-SCTLR2-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr2_el2">SCTLR2_EL2</a>.FDIT 的有效值为 1。

  – <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.FDIT 的有效值为 1。

  – <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-173-SCR2-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr2_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-173-SCR2-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr2_el3">SCR2_EL3</a>.FDIT 的有效值为 1。

- 执行处于 EL1，且下列任一条件为真：

  – <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.FDIT 的有效值为 1。

  – <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-173-SCR2-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr2_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-173-SCR2-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr2_el3">SCR2_EL3</a>.FDIT 的有效值为 1。

- 执行处于 EL2，且 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-173-SCR2-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr2_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-173-SCR2-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr2_el3">SCR2_EL3</a>.FDIT 的有效值为 1。

> #### 注
>
> 不保证 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.DIT 在调试状态下有任何效果，这一点不因 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_fdit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_fdit">FEAT_FDIT</a> 引入的控制项而改变。

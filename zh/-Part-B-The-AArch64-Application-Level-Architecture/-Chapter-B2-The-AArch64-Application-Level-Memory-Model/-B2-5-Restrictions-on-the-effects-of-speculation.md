#### ​B2.5 对推测效应的限制

#### B2.5 对推测效应的限制

*允许的推测下一 PC*（permitted-speculative-next-PC）是以下之一：

- 对于任何既不是无条件分支（立即数）也不是异常生成指令的指令，为其 PC 加四。

- 对于任何指令，为与从当前异常级别产生的同步异常相关联的异常向量。

- 对于直接分支，为 PC 加上操作码立即数字段中包含的偏移量。

- 对于间接分支，为任意地址。

- 与从当前异常级别取得的异步异常相关联的异常向量。

*允许的推测执行指令*（permitted-speculatively-executed-instruction）是在允许的推测下一 PC 处对一条指令的推测执行，其中该 PC 由以下之一产生：

- 一条架构执行的指令。

- 一条允许的推测执行指令。

- 一个异步异常。

Arm 架构对推测的效应施加了若干限制。这些限制包括：

- 在作为 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg">上下文同步事件</a>（Context Synchronization event）的异常返回之后，使用内存属性（M）对某位置（L）的每次加载，都不会推测性地从 L 的一致性顺序中较早的表项读取数据，而只会从异常退出之前使用内存属性 M 对 L 的最近一次存储所生成的表项读取。

- 在作为 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg">上下文同步事件</a>的异常进入之后，使用内存属性（M）对某位置（L）的每次加载，都不会推测性地从 L 的一致性顺序中较早的表项读取数据，而只会从异常进入之前使用内存属性 M 对 L 的最近一次存储所生成的表项读取。

- 当数据在推测下加载且发生转换错误（Translation fault）时，该数据不能用于构成地址、生成条件码，或生成供推测序列中其他指令使用的 SVE 谓词值。

- 由在硬件定义的上下文（context<sub>2</sub>）中运行的指令（I<sub>2</sub>）产生的推测性显式内存读效应，不会推测性地读取由在不同硬件定义的上下文（context<sub>1</sub>）中运行的指令（I<sub>1</sub>）产生的推测性显式内存写效应所写的数据，前提是 I<sub>1</sub> 产生的是 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU 错误</a>（MMU fault）效应而非显式内存写效应。

- 当数据在推测下加载且发生 GPC 错误（GPC fault）时，该数据不能用于构成地址、生成条件码，或生成供推测序列中其他指令使用的 SVE 谓词值，并且推测序列中任何其他指令的执行时序都不是在推测下加载的数据的函数。

- 当启用了第 2 阶段（stage 2）转换，且第 1 阶段（stage 1）转换表表项在推测下加载时发生 GPC 错误时，该表项中的输出地址或下一级表地址不能用于构成供转换表遍历中其他访问使用的地址。

- 粒度保护检查适用于推测性指令取指和推测执行。任何在推测下取指且发生 GPC 错误的指令：

  - 不能因该指令的推测执行而导致任何架构状态或微架构状态的更新，前提是该状态的更新依赖于该指令的内容。

  - 不能被存储在不受 `DC PAPA` 操作影响的缓存中。

- 若 GPCCR_EL3.GPCP == 0，对于其地址的粒度保护检查尚未在架构上得到解决的转换表遍历，其数据不能用于构成后续读访问的地址或用于生成综合征信息，直至粒度保护检查通过为止。

  > #### 注
  >
  > 允许对其粒度保护检查尚未在架构上得到解决的位置进行读访问，意味着 GPT 不会保护非幂等（non-idempotent）位置免受这些推测性读操作的影响。

- 当数据在推测下从对所处推测转换机制而言没有有效转换的位置加载时，该数据不能用于构成地址、生成条件码，或生成供推测序列中其他指令使用的 SVE 谓词值。

- 当数据因 `TLBI` + `DSB` + `ERET` 之后进行的推测性访问而被加载，且所使用的转换已被该 TLBI 使无效时，该数据不能用于构成地址、生成条件码，或生成供推测序列中其他指令使用的 SVE 谓词值。推测序列中任何其他指令的执行时序都不是所加载数据的函数。

- 对系统寄存器的更改不得以能够影响推测性内存访问的方式发生推测，因为该推测性内存访问可能导致微架构状态的改变。

- 对专用寄存器（Special-purpose register）的更改可以推测性地发生。

- 对 Device 内存的访问受到许多有关推测效应的限制。参见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-2-Device-memory?lang=en#chdjgcgc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-2-Device-memory?lang=en#chdjgcgc">Device 内存</a>。

- 执行永不（Execute-never）控制适用于推测性指令取指。参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-4-Effects-on-instruction-execution-permissions-and-restrictions-on-instruction-fetch?lang=en#mdsec_instruction_execution_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-4-Effects-on-instruction-execution-permissions-and-restrictions-on-instruction-fetch?lang=en#mdsec_instruction_execution_permissions">对指令执行权限的影响以及对指令取指的限制</a>。

- 向内存写入新指令时，不要求使用 `SB` 指令来阻止旧代码的推测执行。参见 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K11-Barrier-Litmus-Tests/-K11-5-Cache-and-TLB-maintenance-instructions-and-barriers/-K11-5-2-Instruction-cache-maintenance-instructions?lang=en#babdfifb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K11-Barrier-Litmus-Tests/-K11-5-Cache-and-TLB-maintenance-instructions-and-barriers/-K11-5-2-Instruction-cache-maintenance-instructions?lang=en#babdfifb">指令缓存维护指令</a>。

- 对所有内存类型，均禁止对其他观察者可见的写推测（write speculation）。

- 加载不会推测性地读取在程序顺序上位于该加载本身之后的任何存储所写的数据。

- 从 Armv9.4 起，一条不是允许的推测执行指令的指令（I<sub>1</sub>），不得推测性地执行任何功能——取指、解码或执行因取指或解码而产生的任何副作用之外的功能——来以如下方式改变系统的微架构状态：使其他某段架构执行的代码（code2）能够确定任何架构状态，但由 I<sub>1</sub> 访问的、作为 I<sub>1</sub> 取指和解码的一部分的任何架构状态除外，倘若 I<sub>1</sub> 未推测执行，这些状态本无法被确定。

  当对位置（A<sub>1</sub>）的一个架构性或推测性显式内存写效应（E<sub>1</sub>）已正确同步，使得随后的来自 A<sub>1</sub> 的架构性或推测性指令取指（I<sub>1</sub>）必须观察到 E<sub>1</sub> 时，允许从 I<sub>1</sub> 生成的允许的推测下一 PC 既可以从 E<sub>1</sub> 修改 A<sub>1</sub> 之前的操作码生成，也可以从修改之后的操作码生成。

<!-- -->

<!-- -->

> #### 注
>
> 禁止使用在推测下加载且带有错误的数据来构成地址、条件码或 SVE 谓词值，并不禁止将来自此类位置的值预测（value predicted）数据用于这些目的，前提是数据值预测的训练（training）来自使用该预测的硬件定义上下文。由此带来的一个后果是，值预测的训练不能基于在推测下加载且带有转换错误或权限错误（Permission fault）的数据。

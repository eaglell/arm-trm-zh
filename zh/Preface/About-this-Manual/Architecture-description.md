#### 架构描述

##### 架构描述

Arm<sup>®</sup> A-profile 架构描述 Armv8-A 与 Armv9-A <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babcidja" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babcidja"><em>处理单元</em>（Processing element, PE）</a>的操作。本手册包括以下描述：

- 两种执行状态（Execution state）：AArch64 与 AArch32。

- 指令集：

  - 在 AArch32 状态下，T32 和 A32 指令集，它们与早期版本的 Arm 架构兼容。

  - 在 AArch64 状态下，A64 指令集。

- 决定 PE 运行方式的各个状态，包括当前异常级别（Exception level）和安全状态（Security state），以及在 AArch32 状态下的 PE 模式（PE mode）。

- 异常模型（Exception model）。

- 互处理模型（interprocessing model），支持在 AArch64 状态与 AArch32 状态之间转换。

- 内存模型（memory model），定义内存顺序与内存管理。本手册涵盖 Arm A 架构 profile，包括 Armv8-A 与 Armv9-A，它们定义了*虚拟内存系统架构*（Virtual Memory System Architecture, VMSA）。

- 程序员模型，及其与系统寄存器（System register）的接口，这些寄存器控制大多数 PE 与内存系统特性，并提供状态信息。

- 高级 SIMD（Advanced SIMD）与浮点指令，它们提供高性能的：

  - 单精度、半精度和双精度浮点运算。

  - 双精度、单精度与半精度浮点值之间的转换。

  - 所有指令集中的整数、单精度浮点与半精度浮点向量运算。

  - A64 指令集中的双精度浮点向量运算。

- 安全模型（security model），提供最多四种安全状态（Security state），以支持安全应用与机密计算。

- 虚拟化模型。

- 调试架构（Debug architecture），提供对调试特性的软件访问。

<!-- -->

<!-- -->

<!-- -->

<!-- -->

<!-- -->

本手册给出其所描述指令的汇编语法，即以文本形式描述指令。然而，本手册并不是 Arm 汇编语言的教程，除基础层面之外也不描述 Arm 汇编语言。要有效地使用 Arm 汇编语言，请阅读所用汇编器随附的文档。

本手册组织为若干部分（Part）：

Part A  
介绍 Arm 架构，并概述 AArch64 与 AArch32 执行状态。

Part B  
描述 AArch64 执行状态的应用级视图，即从 EL0 出发的视图。它描述程序员模型与内存模型的应用级视图。

Part C  
描述 A64 指令集，该指令集在 AArch64 执行状态下可用。每条指令的描述还包括该指令在 EL0 执行时的精确效果（描述为*非特权*（unprivileged）执行），包括其使用的任何限制，以及该指令的效果在更高异常级别有何不同。这些信息对编译器、汇编器及其他生成 Arm 机器码的程序的作者和使用者尤为重要。

Part D  
描述 AArch64 执行状态的系统级视图。它包括系统寄存器的细节（其中大多数不能从 EL0 访问），以及程序员模型与内存模型的系统级视图。本部分包括自托管调试（self-hosted debug）的描述。

<!-- -->

Part E  
描述 AArch32 执行状态的应用级视图，即从 EL0 出发的视图。它描述程序员模型与内存模型的应用级视图。

> #### 注
>
> 在 AArch32 状态下，EL0 的执行即 User 模式下的执行。

Part F  
描述 T32 与 A32 指令集，它们在 AArch32 执行状态下可用。这些指令集与早期版本的 Arm 架构向后兼容。本部分描述每条指令在 User 模式下执行时的精确效果（描述为*非特权*执行或 EL0 执行），包括其使用的任何限制，以及该指令的效果在更高异常级别有何不同。这些信息对编译器、汇编器及其他生成 Arm 机器码的程序的作者和使用者尤为重要。

> #### 注
>
> User 模式是软件以非特权方式执行的唯一模式。

Part G  
描述 AArch32 执行状态的系统级视图，该视图总体上与早期版本的 Arm 架构兼容。本部分包括系统寄存器的细节（其中大多数不能从 EL0 访问）以及访问这些寄存器的指令接口。它还描述程序员模型与内存模型的系统级视图。

Part H  
描述外部调试（external debug）的调试架构。它提供配置、断点（breakpoint）与观察点（watchpoint）支持，以及到调试主机的*调试通信通道*（Debug Communications Channel, DCC）。

Part I  
描述架构中与 PE 耦合不紧密、因而通过内存映射接口访问的附加特性。其中一些特性是 <span class="small">OPTIONAL</span>（可选）的。

Part J  
提供描述 Arm 架构各种特性的伪代码。

Part K（附录）  
提供附加信息。某些附录给出的信息不属于 A-profile 架构要求的一部分。每个附录的封面页指明其状态。

<!-- -->

术语表（Glossary）  
定义本手册中使用的具有专门含义的术语。

> #### 注
>
> 微电子行业中通常已被充分理解的术语不包括在术语表中。

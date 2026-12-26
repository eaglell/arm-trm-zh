#### ​A1.1 About the Arm architecture

#### A1.1 关于 Arm 架构

本架构参考手册（Architecture Reference Manual）所描述的 Arm 架构定义了一台抽象机器的行为，该抽象机器称为*处理单元（processing element，PE）*。符合 Arm 架构的实现必须遵循这里所描述的处理单元的行为。本手册既不打算说明如何构建 PE 的具体实现，也不打算在已定义的行为之外限制此类实现的范围。

除非架构另有规定，符合 Arm 架构的实现对于程序员可见的行为，必须与程序在处理单元上按简单顺序执行（simple sequential execution）时的行为相同。程序员可见的行为不包括任何指令的特定执行时间，但要求每条指令在有限时间内执行完成，前提是没有另一个观察者持续修改与执行该指令在架构上所要求的、除显式内存效果（Explicit Memory Effect）之外的某个<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location">位置（Location）</a>相关联的<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_memory_effect" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_memory_effect">内存效果（Memory Effect）</a>。在另一个观察者持续修改与某个内存效果（显式内存效果除外）相关联的位置的情况下，至少有一个观察者必须在有限时间内取得前进（forward progress）。除非另有规定，每条指令在架构上定义的效果也在有限时间内完成。

Arm 架构参考手册还描述了软件使用 PE 的规则。

Arm 架构包括以下定义：

- 关联的调试架构，参见：

  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug?lang=en#bcgefacd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug?lang=en#bcgefacd">AArch64 自托管调试</a>。

  - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug?lang=en#g2bcgefacd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug?lang=en#g2bcgefacd">AArch32 自托管调试</a>。

  - <a href="/documentation/ddi0487/na/-Part-H-External-Debug?lang=en#part_external_debug" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug?lang=en#part_external_debug">外部调试</a>。

- 关联的跟踪架构，这些架构定义了实现者可以随关联的处理器硬件一起实现的跟踪单元。更多信息参见：

  - *Arm<sup>®</sup> Embedded Trace Macrocell Architecture Specification, ETMv4*（ARM IHI 0064）。

  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D3-AArch64-Self-hosted-Trace?lang=en#babbdigf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D3-AArch64-Self-hosted-Trace?lang=en#babbdigf">AArch64 自托管跟踪</a>。

  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension?lang=en#ete_specification" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension?lang=en#ete_specification">嵌入式跟踪扩展（Embedded Trace Extension）</a>。

  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension?lang=en#trbe_specification" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension?lang=en#trbe_specification">跟踪缓冲扩展（Trace Buffer Extension）</a>。

  - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G3-AArch32-Self-hosted-Trace?lang=en#babcggei" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G3-AArch32-Self-hosted-Trace?lang=en#babcggei">AArch32 自托管跟踪</a>。

  <!-- -->

Arm 还针对面向特定产品类别（例如服务器或个人计算机）的系统提供系统架构规范，如 *Arm<sup>®</sup> Server Base System Architecture*（ARM DEN 0029）和 *Arm<sup>®</sup> Base System Architecture*（ARM DEN 0094）。这些规范以本手册中的架构规范为基础，按那些规范中的定义对 本规范中定义的部分可选特性和 <span class="small">IMPLEMENTATION DEFINED</span> 特性加以限制，并规定适用于系统层面的附加特性。

Arm 架构是一种*精简指令集计算机（Reduced Instruction Set Computer，RISC）*架构，具有以下 RISC 架构特征：

- 规模大且统一的寄存器堆。

- *load/store* 架构，即数据处理操作只作用于寄存器内容，而不直接作用于内存内容。

- 简单的寻址模式，所有 load/store 地址仅由寄存器内容和指令字段确定。

该架构定义了 PE 与内存（包括缓存）之间的交互，并包含一个内存转换系统（memory translation system）。它还描述了系统中多个 PE 之间以及 PE 与其他观察者之间的交互方式。

本文档定义 A-profile 架构的第 8 版和第 9 版。

更多信息参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-2-Architecture-profiles?lang=en#cegfdhbj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-2-Architecture-profiles?lang=en#cegfdhbj">架构概要</a>。

Arm 架构支持覆盖很宽性能点范围的实现。实现规模小、性能高以及极低的功耗是 Arm 架构的关键特性。

Arm 架构的一个重要特征是向后兼容性，同时又在各种标准和更专门化的使用场景中为优化实现保留了自由度。

Arm 架构支持：

- 64 位执行状态（Execution state），AArch64。

- 与早期版本 Arm 架构兼容的 32 位执行状态，AArch32。

可选特性在本手册中都明确地进行了定义。

> #### 注
>
> 某特性的 ID 寄存器字段的存在并不意味着该特性是可选的。

两种执行状态都支持浮点指令：

- AArch32 状态提供：

  - 基础指令集中对 32 位通用寄存器进行操作的 SIMD 指令。

  - 对 *SIMD and floating-point register*（SIMD&FP register，SIMD 与浮点寄存器）堆中的寄存器进行操作的高级 SIMD（Advanced SIMD）指令。

  - 对 SIMD&FP 寄存器堆中的寄存器进行操作的标量浮点指令。

- AArch64 状态提供：

  - 对 SIMD&FP 寄存器堆中的寄存器进行操作的高级 SIMD 指令。

  - 对 SIMD&FP 寄存器堆中的寄存器进行操作的标量浮点指令。

    > #### 注
    >
    > A64 指令集不包含对通用寄存器进行操作的 SIMD 指令，因此，一些 AArch64 指令描述中将 SIMD 用作高级 SIMD 的同义词。

  - 对 SVE 寄存器堆中的寄存器进行操作的 SVE 指令。

  - 对 SVE 寄存器堆中的寄存器以及<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-8-ZA-storage?lang=en#beibbjiba1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-8-ZA-storage?lang=en#beibbjiba1">ZA 存储</a>进行操作的 SME 指令。

<!-- -->

> #### 注
>
> 关于本手册所用约定的信息，包括对具有 Arm 特定含义的特定术语使用 <span class="small">SMALL CAPITALS</span>（小型大写字母）的说明，参见<a href="/documentation/ddi0487/na/Preface/Conventions?lang=en#ciaccdgj" class="document-topic" data-document-topic-path="/ddi0487/na/Preface/Conventions?lang=en#ciaccdgj">约定</a>，这些术语在<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#part_glossary" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#part_glossary">术语表</a>中定义。

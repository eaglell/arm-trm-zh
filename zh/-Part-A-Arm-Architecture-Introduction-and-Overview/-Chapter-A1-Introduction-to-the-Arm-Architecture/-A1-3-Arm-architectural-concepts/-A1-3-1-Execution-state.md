##### ​A1.3.1 Execution state

##### A1.3.1 执行状态（Execution state）

执行状态定义了 PE 的执行环境，包括：

- 支持的寄存器宽度。

- 支持的指令集。

- 以下方面的重要内容：

  - 异常（Exception）模型。

  - *虚拟内存系统架构（Virtual Memory System Architecture，VMSA）*。

  - 程序员模型。

执行状态包括：

AArch64  
64 位执行状态。该执行状态：

- 提供 31 个 64 位通用寄存器，其中 X30 用作过程链接寄存器（procedure link register）。

- 提供 64 位*程序计数器（Program Counter，PC）*、*栈指针（stack pointer，SP）*和*异常链接寄存器（Exception Link Register，ELR）*。

- 提供 32 个 128 位寄存器，用于高级 SIMD 向量和标量浮点支持。

- 提供单一指令集 A64。更多信息参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-3-Arm-architectural-concepts/-A1-3-2-The-instruction-sets?lang=en#babggjhj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-3-Arm-architectural-concepts/-A1-3-2-The-instruction-sets?lang=en#babggjhj">指令集</a>。

- 定义 Armv8 异常模型，具有最多四个异常级别（Exception level）EL0 - EL3，构成一个*执行特权（execution privilege）*层次结构，参见<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-1-Exception-levels?lang=en#beiegadj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-1-Exception-levels?lang=en#beiegadj">异常级别</a>。

- 提供对 64 位*虚拟寻址（virtual addressing）*的支持。更多信息（包括地址范围的限制）参见<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture?lang=en#caciiijc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture?lang=en#caciiijc">AArch64 虚拟内存系统架构</a>。

- 定义若干保存 PE 状态的*进程状态（Process state，<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>）*元素。A64 指令集包含直接操作各种 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a> 元素的指令。

- 使用后缀为每个系统寄存器命名，该后缀指示可以访问该寄存器的最低异常级别。

<!-- -->

AArch32  
32 位执行状态。该执行状态：

- 提供 13 个 32 位通用寄存器，以及 32 位的 PC、SP 和*链接寄存器（Link Register，LR）*。LR 同时用作 ELR 和过程链接寄存器。

  其中一些寄存器具有多个*分组（banked）*实例，供 PE 的不同*模式（mode）*使用。

- 提供单个 ELR，用于从 Hyp 模式的异常返回。

- 提供 32 个 64 位寄存器，用于高级 SIMD 向量和标量浮点支持。

- 提供两个指令集：T32 和 A32。更多信息参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-3-Arm-architectural-concepts/-A1-3-2-The-instruction-sets?lang=en#babggjhj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-3-Arm-architectural-concepts/-A1-3-2-The-instruction-sets?lang=en#babggjhj">指令集</a>。

- 支持基于 *PE 模式*的 Armv7-A 异常模型，并将其映射到基于异常级别的 Armv8 异常模型。

- 提供对 32 位虚拟寻址的支持。

- 定义若干保存 PE 状态的*进程状态（<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>）*元素。T32 和 A32 指令集包含直接操作各种 <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a> 元素的指令，以及通过*应用程序状态寄存器（Application Program Status Register，APSR）*或*当前程序状态寄存器（Current Program Status Register，CPSR）*访问 <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a> 的指令。

后面的各小节将给出关于执行状态不同属性的更多信息。

在 AArch64 与 AArch32 两种执行状态之间传递控制称为*交互处理（interprocessing）*。PE 只能在异常级别改变时在执行状态之间切换，并且须遵循<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-10-Interprocessing?lang=en#beiifeaj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-10-Interprocessing?lang=en#beiifeaj">交互处理</a>中给出的规则。这意味着，在不同异常级别执行的各软件层（例如应用程序、操作系统内核和 hypervisor）可以在不同的执行状态中执行。

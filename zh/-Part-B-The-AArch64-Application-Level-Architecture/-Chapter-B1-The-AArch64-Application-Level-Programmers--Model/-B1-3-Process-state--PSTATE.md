#### ​B1.3 进程状态，PSTATE

#### B1.3 进程状态，PSTATE

进程状态，即 PSTATE，是进程状态信息的抽象。所有指令集都提供对 PSTATE 各个要素进行操作的指令。

有关 PSTATE 的系统级视图，请参见<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">进程状态，PSTATE</a>（位于<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model?lang=en#chdjhjjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model?lang=en#chdjhjjc">AArch64 系统级程序员模型</a>）。

以下 PSTATE 信息在 EL0 可访问：

条件标志（Condition flags）  
由置标志的指令设置。它们是：

N  
负数（Negative）条件标志。如果指令的结果被视为二进制补码有符号整数，PE 将其置为：

- 1，如果结果为负。

- 0，如果结果为正或零。

Z  
零（Zero）条件标志。置为：

- 1，如果指令的结果为零。

- 0，其他情况。

结果为零通常表示比较的结果为相等。

C  
进位（Carry）条件标志。置为：

- 1，如果指令产生进位条件，例如加法所产生的无符号溢出。

- 0，其他情况。

V  
溢出（Overflow）条件标志。置为：

- 1，如果指令产生溢出条件，例如加法所产生的有符号溢出。

- 0，其他情况。

条件指令测试 N、Z、C 和 V 条件标志，并将其与该指令的条件码（Condition code）结合，以确定该指令是否必须执行。这样，指令的执行便以先前操作的结果为条件。有关条件执行的更多信息，请参见<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-1-About-the-A64-base-instructions/-C6-1-4-Condition-flags-and-related-instructions?lang=en#cjafjchj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-1-About-the-A64-base-instructions/-C6-1-4-Condition-flags-and-related-instructions?lang=en#cjafjchj">条件标志及相关指令</a>。

异常屏蔽位  
D  
调试异常屏蔽位。当 EL0 被允许修改屏蔽位时，该位可见且可被修改。但是，该位在架构上于 EL0 被忽略。

A  
SError 屏蔽位。

I  
IRQ 中断屏蔽位。

F  
FIQ 中断屏蔽位。

对于每一位，取值为：

0  
异常未被屏蔽。

1  
异常被屏蔽。

在使用 AArch64 状态的 EL0 处的访问取决于 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1">SCTLR_EL1</a>.UMA。

<!-- -->

SME 使能控制  
SM  
*Streaming SVE 模式*使能：

0  
未使能 Streaming SVE 模式。

1  
已使能 Streaming SVE 模式。

参见<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1">Streaming SVE 模式</a>。

ZA  
*ZA 存储*（ZA storage）和 *ZT0 寄存器*使能：

0  
未使能 ZA 存储和 ZT0 寄存器。

1  
已使能 ZA 存储和 ZT0 寄存器。

参见<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-7-About-PSTATE-ZA?lang=en#beihfiejg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-7-About-PSTATE-ZA?lang=en#beihfiejg9">关于 PSTATE.ZA</a>、<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-8-ZA-storage?lang=en#beibbjiba1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-8-ZA-storage?lang=en#beibbjiba1">ZA 存储</a> 和 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-13-SME2-ZT0-register?lang=en#beicdfdef8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-13-SME2-ZT0-register?lang=en#beicdfdef8">SME2 ZT0 寄存器</a>。

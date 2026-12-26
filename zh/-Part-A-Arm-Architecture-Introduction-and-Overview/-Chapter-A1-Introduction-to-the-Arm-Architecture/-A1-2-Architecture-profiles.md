#### ​A1.2 Architecture profiles

#### A1.2 架构概要（Architecture profile）

Arm 架构自推出以来已经发生了显著的演进，并且 Arm 仍在持续开发它。迄今为止已定义了九个主要的架构版本，以版本号 1 到 9 表示。其中，前三个版本现已废弃。

通用名称 AArch64 和 AArch32 分别描述 64 位和 32 位执行状态：

AArch64  
是 64 位执行状态，即地址保存在 64 位寄存器中，并且基础指令集中的指令可以使用 64 位寄存器进行处理。AArch64 状态支持 A64 指令集。

AArch32  
是 32 位执行状态，即地址保存在 32 位寄存器中，并且基础指令集中的指令使用 32 位寄存器进行处理。AArch32 状态支持 T32 和 A32 指令集。

> #### 注
>
> *基础指令集（Base instruction set）*由除浮点指令之外的支持指令组成。

更多信息参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-3-Arm-architectural-concepts/-A1-3-1-Execution-state?lang=en#cacgigba" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-3-Arm-architectural-concepts/-A1-3-1-Execution-state?lang=en#cacgigba">执行状态</a>和<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-3-Arm-architectural-concepts/-A1-3-2-The-instruction-sets?lang=en#babggjhj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-3-Arm-architectural-concepts/-A1-3-2-The-instruction-sets?lang=en#babggjhj">指令集</a>两节。

Arm 定义了三种架构概要：

A  
应用（Application）概要，在本手册中描述：

- 支持基于*内存管理单元（Memory Management Unit，MMU）*的*虚拟内存系统架构（Virtual Memory System Architecture，VMSA）*。

- 支持 A64、A32 和 T32 指令集。

R  
实时（Real-time）概要：

- 支持基于*内存保护单元（Memory Protection Unit，MPU）*的*受保护内存系统架构（Protected Memory System Architecture，PMSA）*。

- 在 R-profile AArch64 架构中支持可选的、基于 MMU 的 VMSA。

- 若实现 R-profile AArch64 架构，则支持 A64 指令集；若实现 R-profile AArch32 架构，则支持 A32 和 T32 指令集。

M  
微控制器（Microcontroller）概要：

- 实现专为低延迟中断处理设计的程序员模型，具有寄存器硬件压栈（hardware stacking）以及支持用高级语言编写中断处理程序的能力。

- 支持基于 MPU 的 PMSA。

- 支持 T32 指令集的一个变体。

本手册仅描述 Armv8-A 和 Armv9-A。关于 R 和 M 架构概要以及更早的 Arm 架构版本的信息，参见：

- *Arm<sup>®</sup> Architecture Reference Manual, for Armv8-R AArch64 architecture profile*。

- *Arm<sup>®</sup> Architecture Reference Manual, for Armv8-R AArch32 architecture profile*。

- *ARM<sup>®</sup> Architecture Reference Manual ARMv7-A and ARMv7-R edition*。

- *Armv8-M Architecture Reference Manual*。

- *Armv7-M Architecture Reference Manual*。

- *Armv6-M Architecture Reference Manual*。

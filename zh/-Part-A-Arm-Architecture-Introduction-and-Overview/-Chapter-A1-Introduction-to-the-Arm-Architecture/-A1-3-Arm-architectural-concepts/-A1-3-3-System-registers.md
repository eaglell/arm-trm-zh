##### ​A1.3.3 System registers

##### A1.3.3 系统寄存器

系统寄存器提供架构化特性的控制与状态信息。

系统寄存器使用标准命名格式：\<register_name\>.\<bit_field_name\> 来标识具体的寄存器以及寄存器内部的控制位和状态位。

位也可以按其在寄存器中的数值位置来描述，形式为 \<register_name\>\[x:y\]，或使用通用形式 bits\[x:y\]。

此外，在 AArch64 状态中，大多数寄存器名称在寄存器名后附加可访问该寄存器的最低异常级别作为后缀：

- \<register_name\>\_ELx，其中 x 为 0、1、2 或 3。

关于异常级别的信息，参见<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-1-Exception-levels?lang=en#beiegadj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-1-Exception-levels?lang=en#beiegadj">异常级别</a>。

系统寄存器包括：

- 本手册中描述的以下寄存器：

  - 通用系统控制寄存器。

  - 调试寄存器。

  - RAS 寄存器。

  - 通用定时器（Generic Timer）寄存器。

  - 可选的性能监视（Performance Monitor）寄存器。

  - 可选的活动监视（Activity Monitors）寄存器。

  - 可选的可伸缩向量扩展（Scalable Vector Extension）寄存器。

  - 在 Armv9 中可选的跟踪系统（Trace System）寄存器。

- 可选地，一个或多个由其他 Arm 架构规范定义的下列寄存器组：

  - *Arm<sup>®</sup> Embedded Trace Macrocell Architecture Specification, ETMv4* 中定义的跟踪系统寄存器。

  - *通用中断控制器（Generic Interrupt Controller，GIC）*系统寄存器，参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-3-Arm-architectural-concepts/-A1-3-3-System-registers?lang=en#cacfgdgh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-3-Arm-architectural-concepts/-A1-3-3-System-registers?lang=en#cacfgdgh">Arm 通用中断控制器系统寄存器</a>。

<!-- -->

关于 AArch64 系统寄存器的信息，参见<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions?lang=en#autogen_registers_aarch64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions?lang=en#autogen_registers_aarch64">AArch64 系统寄存器描述</a>。

关于 AArch32 系统寄存器的信息，参见<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions?lang=en#autogen_registers_aarch32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions?lang=en#autogen_registers_aarch32">AArch32 系统寄存器描述</a>。

###### A1.3.3.1 Arm 通用中断控制器系统寄存器

从 Arm 通用中断控制器架构的第 3 版（GICv3）开始，GIC 架构规范为其部分功能定义了系统寄存器接口。本手册中的系统寄存器汇总包含了这些寄存器，参见：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D23-AArch64-System-Register-Encoding/-D23-3-Moves-to-and-from-non-debug-System-registers--Special-purpose-registers/-D23-3-1-Instructions-for-accessing-non-debug-System-registers?lang=en#babibbhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D23-AArch64-System-Register-Encoding/-D23-3-Moves-to-and-from-non-debug-System-registers--Special-purpose-registers/-D23-3-1-Instructions-for-accessing-non-debug-System-registers?lang=en#babibbhf">关于 GIC 系统寄存器</a>，了解 AArch64 GIC 系统寄存器的更多信息。
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-2-Full-list-of-AArch32-VMSA-System-registers-in-the---coproc----0b1111--encoding-space?lang=en#cihedeae" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-2-Full-list-of-AArch32-VMSA-System-registers-in-the---coproc----0b1111--encoding-space?lang=en#cihedeae">关于 GIC 系统寄存器</a>，了解 AArch32 GIC 系统寄存器的更多信息。

<!-- -->

这些小节仅给出 GIC 系统寄存器的简要概述。更多信息（包括各寄存器的描述）参见 *Arm<sup>®</sup> Generic Interrupt Controller Architecture Specification, GIC architecture version 3 and version 4*（ARM IHI 0069）和 *Arm<sup>®</sup> Generic Interrupt Controller Architecture Specification, GIC architecture version 5*（ARM IHI 111701）。

> #### 注
>
> 更早版本 GIC 架构的程序员模型完全基于内存映射。

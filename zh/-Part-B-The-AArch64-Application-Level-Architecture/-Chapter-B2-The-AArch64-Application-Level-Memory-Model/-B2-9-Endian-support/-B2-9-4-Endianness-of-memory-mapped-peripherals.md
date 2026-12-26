##### ​B2.9.4 内存映射外设的
字节序

##### B2.9.4 内存映射外设的字节序

Arm 架构中定义的所有内存映射外设必须为小端（little-endian）。

适用该要求的外设包括：

- 到调试器或交叉触发接口（Cross Trigger Interface）的内存映射寄存器接口，参见 <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers?lang=en#cihcaddh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers?lang=en#cihcaddh">关于外部调试寄存器</a>。

- 到通用定时器（Generic Timer）系统级实现的内存映射寄存器接口，参见 <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer?lang=en#cegiiegb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer?lang=en#cegiiegb">通用定时器的系统级实现</a>。

- 到性能监视器（Performance Monitors）的内存映射寄存器接口，参见 <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I3-Recommended-External-Interface-to-the-Performance-Monitors?lang=en#cegdjdjd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I3-Recommended-External-Interface-to-the-Performance-Monitors?lang=en#cegdjdjd">性能监视器的推荐外部接口</a>。

- 到活动监视器（Activity Monitors）的内存映射寄存器接口，参见 <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I4-Recommended-External-Interface-to-the-Activity-Monitors?lang=en#recextiact" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I4-Recommended-External-Interface-to-the-Activity-Monitors?lang=en#recextiact">活动监视器的推荐外部接口</a>。

- 到内存系统资源分区与监控架构（MPAM）的内存映射寄存器接口，参见 *Arm® Memory System Resource Partitioning and Monitoring (MPAM) System Component Specification*（ARM IHI 0099，Arm 内存系统资源分区与监控系统组件规范）。

- 到 Arm 通用中断控制器的内存映射寄存器接口，参见 *ARM<sup>®</sup> Generic Interrupt Controller Architecture Specification, GIC architecture version 3 and version 4*（ARM 通用中断控制器架构规范，GIC 架构版本 3 和版本 4）。

- 到 Arm 跟踪组件的内存映射寄存器接口。例如参见 *Arm<sup>®</sup> Embedded Trace Macrocell Architecture Specification, ETMv4*（Arm 嵌入式跟踪宏单元架构规范，ETMv4）。

<!-- -->

<!-- -->

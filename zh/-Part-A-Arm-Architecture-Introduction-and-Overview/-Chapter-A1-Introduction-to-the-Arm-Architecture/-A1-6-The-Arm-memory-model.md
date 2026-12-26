#### ​A1.6 The Arm memory model

#### A1.6 Arm 内存模型

Arm 内存模型（memory model）支持：

- 在非对齐内存访问时产生异常。

- 限制应用程序对指定内存区域的访问。

- 将执行的指令所提供的*虚拟地址*（virtual address, VA）转换为*物理地址*（physical address, PA）。

- 在大端与小端之间更改多字节数据的解释方式。

- 控制对内存的访问顺序。

- 控制缓存和地址转换结构。

- 同步多个 PE 对共享内存的访问。

- 控制和防止对内存的推测性访问的屏障（barrier）。

VA 支持取决于执行状态（Execution state），如下所示：

AArch64 状态  
支持 64 位虚拟寻址，由转换控制寄存器（Translation Control Register）确定所支持的 VA 范围。在 EL1 和 EL0 执行时支持两个独立的 VA 范围，每个范围具有各自的转换控制。

AArch32 状态  
支持 32 位虚拟寻址，由转换控制寄存器确定所支持的 VA 范围。对于在 EL1 和 EL0 的执行，系统软件可以将 VA 范围划分为两个子范围，每个子范围具有各自的转换控制。

所支持的 PA 空间为 <span class="small">IMPLEMENTATION DEFINED</span>，并且可由系统软件发现。

无论处于何种执行状态，*虚拟内存系统架构*（Virtual Memory System Architecture, VMSA）都可以将 VA 转换为所支持的 PA 空间中任意位置的内存块或页。

有关更多信息，另见：

对于在 AArch64 状态下的执行  
- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model?lang=en#chdhjjgh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model?lang=en#chdhjjgh">The AArch64 Application Level Memory Model</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model?lang=en#beididbi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model?lang=en#beididbi">The AArch64 System Level Memory Model</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture?lang=en#caciiijc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture?lang=en#caciiijc">The AArch64 Virtual Memory System Architecture</a>.

<!-- -->

对于在 AArch32 状态下的执行  
- <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model?lang=en#cegjcbcj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model?lang=en#cegjcbcj">The AArch32 Application Level Memory Model</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model?lang=en#chdihfbb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model?lang=en#chdihfbb">The AArch32 System Level Memory Model</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture?lang=en#chdbceda" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture?lang=en#chdbceda">The AArch32 Virtual Memory System Architecture</a>.
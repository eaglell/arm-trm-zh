#### ​B1.2 AArch64 执行状态中的
寄存器

#### B1.2 AArch64 执行状态中的寄存器

在使用 AArch64 的 EL0 处可见以下寄存器：

R0-R30  
31 个通用寄存器，R0 到 R30。每个都可按以下方式访问：

- 名为 X0 到 X30 的 64 位通用寄存器。

- 名为 W0 到 W30 的 32 位通用寄存器。

<div id="fig_beibjeid" class="documents-fignone">

<div>

<span class="documents-figcap">图 B1-1 通用寄存器命名</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a850?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a850" alt="General-purpose register naming" />

</div>

X30 通用寄存器用作过程调用链接寄存器。

SP  
64 位专用栈指针（Stack Pointer）寄存器。栈指针的最低有效 32 位可以使用寄存器名 WSP 访问。

在指令中使用 SP 作为操作数，表示使用当前栈指针。

> #### 注
>
> 栈指针与 16 字节边界的对齐可在 EL1 配置。更多信息请参见《Arm 64 位架构过程调用标准》（*Procedure Call Standard for the Arm 64-bit Architecture*）。

PC  
64 位程序计数器（Program Counter），保存当前指令的地址。

软件不能直接写入 PC。PC 只能在分支、异常进入或异常返回时被更新。

> #### 注
>
> 尝试执行非字对齐的 A64 指令会产生 PC 对齐故障，参见<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-10-Program-Counter-and-stack-pointer-alignment?lang=en#mdsec_pc_alignment_checking" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-10-Program-Counter-and-stack-pointer-alignment?lang=en#mdsec_pc_alignment_checking">PC 对齐检查</a>。

<!-- -->

<span id="beigjidgi0">V0-V31</span>  
32 个 SIMD&FP 寄存器，V0 到 V31。每个都可按以下方式访问：

- 名为 Q0 到 Q31 的 128 位寄存器。

- 名为 D0 到 D31 的 64 位寄存器。

- 名为 S0 到 S31 的 32 位寄存器。

- 名为 H0 到 H31 的 16 位寄存器。

- 名为 B0 到 B31 的 8 位寄存器。

- 128 位元素向量。参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#fig_babhigai" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#fig_babhigai">图 A1-1</a>。

- 64 位元素向量。参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#fig_babhigai" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#fig_babhigai">图 A1-1</a>。

当寄存器名所描述的位数未占满整个 SIMD&FP 寄存器时，该名称指的是最低有效位。参见<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#fig_cegcbhig" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#fig_cegcbhig">图 B1-2</a>。

有关数据类型和向量格式的更多信息，请参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types?lang=en#babhibee" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types?lang=en#babhibee">支持的数据类型</a>。

<div id="fig_cegcbhig" class="documents-fignone">

<div>

<span class="documents-figcap">图 B1-2 SIMD 和浮点寄存器命名</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b355?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b355" alt="SIMD and floating-point register naming" />

</div>

<!-- -->

FPCR、FPSR  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a> 是浮点控制寄存器。<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a> 是浮点状态寄存器。

<!-- -->

<span id="beifadjbg4">Z0-Z31</span>  
32 个等长的 SVE 可伸缩向量寄存器，Z0 到 Z31。每个寄存器都可按以下方式访问：

- 长度可配置的元素向量。长度 VL 为 2 的幂，最小为 128 位，最大为不大于 2048 位的 <span class="small">IMPLEMENTATION DEFINED</span> 上限。参见<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#fig_beighcffg5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#fig_beighcffg5">图 B1-3</a>、<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-2-SVE-vector-formats?lang=en#fig_babdefcga4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-2-SVE-vector-formats?lang=en#fig_babdefcga4">图 A1-5</a> 以及<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-2-Configurable-SVE-vector-lengths?lang=en#beijgdghi3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-2-Configurable-SVE-vector-lengths?lang=en#beijgdghi3">可配置的 SVE 向量长度</a>。

- SIMD&FP 寄存器，如<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#beigjidgi0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#beigjidgi0">V0-V31</a> 中所述。每个 Zn 寄存器的 Bits\[127:0\] 保存对应编号的 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#beigjidgi0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#beigjidgi0">V0-V31</a> SIMD&FP 寄存器，如<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#fig_beighcffg5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#fig_beighcffg5">图 B1-3</a> 所示：

<div id="fig_beighcffg5" class="documents-fignone">

<div>

<span class="documents-figcap">图 B1-3 SVE 可伸缩向量寄存器命名</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a53?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a53" alt="SVE scalable vector register naming" />

</div>

另见：

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-1-Maximum-implemented-SVE-vector-lengths?lang=en#beiceffjj1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-1-Maximum-implemented-SVE-vector-lengths?lang=en#beiceffjj1">已实现的最大 SVE 向量长度</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-2-Configurable-SVE-vector-lengths?lang=en#beijgdghi3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-2-Configurable-SVE-vector-lengths?lang=en#beijgdghi3">可配置的 SVE 向量长度</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-3-Treatment-of-SVE-scalable-vector-registers?lang=en#beijagebg2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-3-Treatment-of-SVE-scalable-vector-registers?lang=en#beijagebg2">SVE 可伸缩向量寄存器的处理</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-4-SVE-writes-of-scalar-values-to-registers?lang=en#cacjahefa5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-4-SVE-writes-of-scalar-values-to-registers?lang=en#cacjahefa5">SVE 标量值写入寄存器</a>。

<span id="beicccdhg2">P0-P15</span>  
16 个 SVE 谓词寄存器，名为 P0 到 P15。每个 SVE 谓词寄存器为 SVE 标量向量寄存器的每个字节保存一位。

> #### 注
>
> *已实现的最大 SVE 谓词长度*是*已实现的最大 SVE 向量长度*除以 8。参见<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-1-Maximum-implemented-SVE-vector-lengths?lang=en#beiceffjj1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-1-Maximum-implemented-SVE-vector-lengths?lang=en#beiceffjj1">已实现的最大 SVE 向量长度</a>。

另见<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#beicjehdj1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#beicjehdj1">向量谓词化</a>。

FFR  
专用的 SVE 首故障寄存器（First Fault Register），其大小和格式与 SVE 谓词寄存器 P0-P15 相同。参见<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state/-B1-2-1-FFR--First-Fault-Register?lang=en#cihcgjcce4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state/-B1-2-1-FFR--First-Fault-Register?lang=en#cihcgjcce4">FFR，首故障寄存器</a>。

ZA  
能够保存二维字节数组的架构状态。参见<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-8-ZA-storage?lang=en#beibbjiba1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-8-ZA-storage?lang=en#beibbjiba1">ZA 存储</a>。

<span id="beighedfg5">ZT0</span>  
512 位 SME2 查找表寄存器。参见<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-13-SME2-ZT0-register?lang=en#beicdfdef8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-13-SME2-ZT0-register?lang=en#beicdfdef8">SME2 ZT0 寄存器</a>。

另见：

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state/-B1-2-2-System-registers?lang=en#beijgicj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state/-B1-2-2-System-registers?lang=en#beijgicj">系统寄存器</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state/-B1-2-3-Pseudocode-description-of-registers-in-AArch64-state?lang=en#chdbibdd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state/-B1-2-3-Pseudocode-description-of-registers-in-AArch64-state?lang=en#chdbibdd">AArch64 状态中寄存器的伪代码描述</a>。

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-2-Registers-for-instruction-processing-and-exception-handling?lang=en#beijccai" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-2-Registers-for-instruction-processing-and-exception-handling?lang=en#beijccai">用于指令处理和异常处理的寄存器</a>。

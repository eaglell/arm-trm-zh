##### ​B2.3.1 基本定义

##### B2.3.1 基本定义

Arm 内存模型提供了一组定义，用于对允许的内存访问序列构造条件。

<span id="term_location">位置</span>  
*位置（Location）*是内存位置（Memory Location）或标签位置（Tag Location）。*内存位置*是与物理地址空间中某个地址相关联的一个字节的数据。*标签位置*是与物理地址空间中某个地址相关联的一个 4 位 MTE 分配标签（Allocation Tag）。

<span id="term_effects">效应</span>  
一条指令的*效应（Effects）*可以是：

- 寄存器效应（Register Effects）。

- 内存效应（Memory Effects）。

- 显式内存效应（Explicit Memory Effects）。

- 隐式 TTD 内存效应（Implicit TTD Memory Effects）。

- 标签内存效应（Tag Memory Effects）。

- 隐式指令内存读取效应（Implicit Instruction Memory Read Effects）。

- 屏障效应（Barrier Effects）。

- 指令取指屏障效应（Instruction Fetch Barrier Effects）。

- 条件分支效应与内在分支效应（Conditional Branching, and Intrinsic Branching Effects）。

- 故障效应、异常进入效应与异常返回效应（Fault Effects, Exception Entry, and Exception Return Effects）。

- TLBI 效应、已完成 TLBI 效应与无效化范围（TLBI Effects, Completed TLBI Effects and Invalidation Scopes）。

- TLBUncacheable 效应。

- DC CVAU 效应。

- IC 效应、已完成 IC 效应（IC Effects, Completed IC Effects）。

- 空效应（Empty Effects）。

程序顺序  
当且仅当指令 I<sub>1</sub> 在程序指定的顺序中位于指令 I<sub>2</sub> 之前时，指令 I<sub>1</sub> 的效应 E<sub>1</sub> 在程序顺序上位于指令 I<sub>2</sub> 的效应 E<sub>2</sub> 之前。一条指令产生的每个效应都有一个唯一的效应标识符，用于在同一条指令所产生的效应中刻画它。

<span id="term_register_effect">寄存器效应</span>  
一条指令的*寄存器效应*是该指令的寄存器读取或寄存器写入。寄存器效应仅涉及：

- 从 R0 到 R30 的通用寄存器，不包括零寄存器。

- SVE 寄存器。

- SIMD/FP 寄存器。

- PSTATE.NZCV。

- 对可读系统寄存器的直接读取。

- 对可写系统寄存器的直接写入。

- 对可读专用寄存器（Special-purpose register）的直接读取。

- 对可写专用寄存器的直接写入。

对于访问寄存器的指令，指令每读取一个寄存器就产生一个寄存器读取效应（Register Read Effect），每写入一个寄存器就产生一个寄存器写入效应（Register Write Effect）。一条指令可以同时产生寄存器读取效应和写入效应。

<span id="term_memory_effect">内存效应</span>  
一条指令的*内存效应*是该指令来自内存的读取或写入效应。对于访问内存的指令，指令每读取一个<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location">位置</a>就产生一个内存读取效应（Memory Read Effect），每写入一个<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location">位置</a>就产生一个内存写入效应（Memory Write Effect）。一条指令可以同时产生内存读取效应和写入效应。

<span id="term_explicit_memory_effect">显式内存效应</span>  
*显式内存效应*是由以下之一产生的内存读取或内存写入效应：

- 加载指令、存储指令、原子指令、Tag and Data 存储指令、`DC ZVA`、`DC GZVA` 或 `STZGM`；用于访问由该指令的以下任一操作数所寻址的内存位置：

  - `Xn|SP` 操作数，加上任何适用的偏移。

  - `PC` 加上由 \<`label`\> 参数指定的偏移。

- Tag 加载指令、Tag 存储指令、Tag and Data 存储指令、批量分配标签访问指令、`DC GZVA` 或 `DC GVA`；用于访问由该指令的 `Xn|SP` 操作数加上任何适用偏移所寻址的标签位置。

- Memory Copy 或 Memory Set 指令；用于访问由该指令的 `Xs` 或 `Xd` 操作数寻址的内存位置，包括该指令的 `Xn` 操作数所指定范围内的所有字节。

- 带标签设置的 Memory Set 指令；用于访问由该指令的 `Xs` 或 `Xd` 操作数寻址的标签位置，包括该指令的 `Xn` 操作数所指定范围内的所有分配标签。

- 因 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_nv2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_nv2">FEAT_NV2</a> 而被转换为内存效应的 `MRS` 或 `MSR` 指令；用于访问由 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-226-VNCR-EL2--Virtual-Nested-Control-Register?lang=en#reg_aarch64_vncr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-226-VNCR-EL2--Virtual-Nested-Control-Register?lang=en#reg_aarch64_vncr_el2">VNCR_EL2</a> 加上指定寄存器的偏移所寻址的内存位置。

> #### Note
>
> 预取内存指令不产生任何显式内存效应。

隐式 TTD 内存效应  
*隐式转换表描述符内存效应（Implicit Translation Table Descriptor Memory Effects，隐式 TTD 内存效应）*是由地址转换引起的对转换表描述符的内存读取或写入效应。隐式 TTD 内存写入效应对应于修改 TTD 的访问标志（Access flag）或脏状态（dirty state）的硬件更新。

关于访问标志或脏状态的硬件更新的更多信息，参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-1-The-Access-flag?lang=en#mdsec_hardware_management_of_the_access_flag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-1-The-Access-flag?lang=en#mdsec_hardware_management_of_the_access_flag">访问标志的硬件管理</a>和 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#mdsec_hardware_management_of_the_dirty_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#mdsec_hardware_management_of_the_dirty_state">脏状态的硬件管理</a>。

> #### Note
>
> 即使不存在对应架构执行的指令，也可能发生针对访问标志的隐式 TTD 内存写入效应，在这种情况下，该隐式 TTD 内存写入效应被认为是自发的（autonomous）。自发的隐式 TTD 内存写入效应不受适用于架构执行指令的隐式 TTD 内存写入效应的那些排序关系的约束。

标签内存效应  
*标签内存效应*是内存效应的一个子集。标签内存效应指对<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location">标签位置</a>的内存读取或写入效应。例如：

- `LDG` 和 `LDGM` 指令为其对<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location">标签位置</a>的读取产生一个显式标签内存读取效应。

- `STG`、`STZG`、`STGM`、`ST2G`、`STZ2G`、`STZGM`、`STGP`、`SETGP*`、`SETGM*`、`SETGE*`、`DC GZVA` 和 `DC GVA` 指令为其对<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location">标签位置</a>的每次写入产生一个显式标签内存写入效应。

- 一次 Tag Checked 内存访问为其对<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location">标签位置</a>的读取产生一个隐式标签内存读取效应，同时产生一个显式数据内存效应。

隐式指令内存读取效应  
*隐式指令内存读取效应*指因指令取指而产生的内存读取效应。

屏障效应  
屏障指令产生*屏障效应*。在本章中，所产生的效应以指令命名。因此，ISB 指令产生 ISB 效应，DMB 指令产生 DMB 效应，DSB 指令产生 DSB 效应。

在提及 DMB 效应时使用以下约定：

- DMB FULL 效应由不带 LD 或 ST 限定符的 DMB 指令产生。

- DMB LD 效应由带 LD 限定符的 DMB 指令产生。

- DMB ST 效应由带 ST 限定符的 DMB 指令产生。

在提及 DSB 效应时使用以下约定：

- DSB FULL 效应由不带 LD 或 ST 限定符的 DSB 指令产生。

- DSB LD 效应由带 LD 限定符的 DSB 指令产生。

- DSB ST 效应由带 ST 限定符的 DSB 指令产生。

<!-- -->

指令取指屏障效应  
*指令取指屏障效应（Instruction Fetch Barrier Effect，IFBE）*由以下任一情况产生：

- 一次<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg">上下文同步事件（Context Synchronization event）</a>。

- 到 ELx 的异常进入，无论 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.EIS 的值如何，只要异常是因以下任何一种以外的原因而产生的：

  - 未被陷入（trap）的 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-471-SVC?lang=en#isa_svc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-471-SVC?lang=en#isa_svc"><code>SVC</code></a> 指令执行。
  - 未被禁用的 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-175-HVC?lang=en#isa_hvc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-175-HVC?lang=en#isa_hvc"><code>HVC</code></a> 指令执行。
  - 未被陷入或禁用的 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-375-SMC?lang=en#isa_smc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-375-SMC?lang=en#isa_smc"><code>SMC</code></a> 指令执行。
  - <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-24-BKPT?lang=en#isa_bkpt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-24-BKPT?lang=en#isa_bkpt"><code>BKPT</code></a> 指令执行。
  - <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-49-BRK?lang=en#isa_brk" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-49-BRK?lang=en#isa_brk"><code>BRK</code></a> 指令执行。

> #### Note
>
> - 如果未实现 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_exs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_exs">FEAT_ExS</a>，或实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_exs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_exs">FEAT_ExS</a> 且 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.EOS 字段为 1，则异常返回效应是一个 IFBE，因为它是一次<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg">上下文同步事件</a>。
>
> - 如果未实现 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_exs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_exs">FEAT_ExS</a>，或实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_exs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_exs">FEAT_ExS</a> 且 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.EIS 字段为 1，则因上述被排除的异常而产生的异常进入效应是 IFBE，因为它们是<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg">上下文同步事件</a>。

<!-- -->

条件分支效应与内在分支效应  
当在执行流的两条可能路径之间做出选择时，会产生*分支效应（Branching Effects）*。分支效应表示此类决策点。

*条件分支效应（Conditional Branching Effects）*由条件分支指令产生，即由于对条件的求值而做出可能影响其他后续指令执行流的选择时。

因转换产生的*内在分支效应（Intrinsic Branching Effects）*发生在：由于读取 TTD 而在引发故障（例如描述符无效时）与执行物理访问之间做出选择时。内在分支效应表示此类决策点。

因标签检查产生的内在分支效应发生在：由于读取标签而在引发故障（即因标签检查失败）与执行物理访问之间做出选择时。内在分支效应表示此类决策点。

因指令取指产生的内在分支效应发生在：由于读取并解码指令而在引发故障（例如作为取指到非法指令的结果）与继续执行有效指令之间做出选择时。内在分支效应表示此类决策点。

> #### Note
>
> 条件选择（Conditional Selection）指令和比较并交换（Compare-and-Swap）指令产生内在分支效应。

故障效应、异常进入与异常返回效应  
遇到<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_fault">故障（fault）</a>的指令产生故障效应（Fault Effect）。遇到导致同步异常的故障的指令产生一个同时也是异常进入效应（Exception Entry Effect）的故障效应，例如由于读取无效 TTD 或取指到非法指令。

ERET 指令产生异常返回效应（Exception Return Effect）。

由 MMU 产生的故障效应称为 MMU 故障效应（MMU Fault Effect）。MMU 产生的完整故障列表参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-1-MMU-fault-types?lang=en#mdsec_mmu_fault_types" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-1-MMU-fault-types?lang=en#mdsec_mmu_fault_types">MMU 故障类型</a>。

由失败的标签检查产生的故障效应称为 TagCheck 故障效应（TagCheck Fault Effect）。

> #### Note
>
> - 遇到异步标签检查故障的指令产生一个不是异常进入效应的 TagCheck 故障效应。
>
> - 遇到同步标签检查故障的指令产生一个同时也是异常进入效应的 TagCheck 故障效应。

TLBI 效应、已完成 TLBI 效应与无效化范围  
*TLBI 效应*由 TLBI 指令产生。

如果 TLBI 效应 E<sub>1</sub> 在程序顺序上位于某个 DSB FULL 效应之前，则 E<sub>1</sub> 是已完成 TLBI 效应（Completed TLBI Effect）。

TLBI 效应的*无效化范围（Invalidation scope）*是一组内存效应。对于虚拟地址 *x*，如果 *x* 在该 TLBI 指令的范围内，则对 *x* 的 TTD 的内存读取或写入效应位于该 TLBI 效应的无效化范围内。TLBI 指令范围的完整描述参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance/-D8-17-6-TLB-maintenance-instructions?lang=en#mdsec_tlb_maintenance_instruction_scope" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance/-D8-17-6-TLB-maintenance-instructions?lang=en#mdsec_tlb_maintenance_instruction_scope">TLB 维护指令范围</a>。

TLBUncacheable 效应  
如果 MMU 故障效应属于以下之一，则它是 TLBUncacheable 的：

- 转换故障效应（Translation Fault Effect）。

- 访问标志故障效应（Access Flag Fault Effect）。

- 地址大小故障效应（Address Size Fault Effect）。

- 转换表遍历上的同步外部中止，且无法确定该 TTD 否则是否会产生转换故障、访问标志故障或地址大小故障效应。

  > #### Note
  >
  > 权限故障效应（Permission Fault Effect）不是 TLBUncacheable 的。

DC 效应  
除 `DC ZVA, <Xt>`、`DC GVA, <Xt>` 和 `DC GZVA, <Xt>` 之外的所有 `DC <dc_op>` 指令都产生 DC 效应。所产生的效应以产生它的指令命名。例如，一条 `DC CVAU, <Xt>` 指令对由 `<Xt>` 指定的<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location">位置</a>产生一个 DC CVAU 效应。

DC 效应包括所有 `DC <dc_op>` 效应。

> #### Note
>
> DC CVAU 效应是唯一在<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-9-Definition-of-an-Architecturally-Allowed-Execution?lang=en#chdbcfgj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-9-Definition-of-an-Architecturally-Allowed-Execution?lang=en#chdbcfgj">外部可见性要求</a>范围内的 DC 效应。

IC 效应  
IC 指令产生 IC 效应。所产生的 IC 效应以产生它的指令命名。具体而言：

- 一条 `IC IVAU, <Xt>` 指令产生一个 IC IVAU 效应。

- 一条 `IC IALLU` 指令产生一个 IC IALLU 效应。

- 一条 `IC IALLUIS` 指令产生一个 IC IALLUIS 效应。

IC 效应是 IC IVAU 效应、IC IALLU 效应和 IC IALLUIS 效应的集合。

空效应  
*空效应（Empty Effects）*由这样的指令产生：由一个分支效应表示的决策点不会导致由该决策产生的进一步动作。例如，当实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_async" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_async">FEAT_MTE_ASYNC</a> 且标签检查故障被异步报告时，一次成功的标签比较产生一个空效应。

低位  
地址的*低位（Low-order Bits）*是在输入地址到输出地址的转换过程中保持不变的位。保持不变的低位位数取决于转换粒度（translation granule）大小。

相同低位  
如果效应 E<sub>1</sub> 的地址的低位与效应 E<sub>2</sub> 的地址的低位相匹配，则两个效应 E<sub>1</sub> 和 E<sub>2</sub> 具有相同低位（Same Low-order Bits）。

> #### Note
>
> 与 MMU 故障效应相关联的地址是 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#far_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#far_elx">FAR_ELx</a> 中指示的故障地址。

具有有效物理地址的效应  
如果以下之一成立，则效应 E<sub>1</sub> 是具有有效物理地址的效应（Effect with a valid Physical Address）：

- E<sub>1</sub> 是内存效应。

- E<sub>1</sub> 是 DC 效应。

- E<sub>1</sub> 是 IC 效应。

> #### Note
>
> 在访问物理地址会产生 MMU 故障的情形下，PE 不产生相应的内存效应、DC 效应或 IC 效应。

同一位置  
如果以下之一成立，则效应 E<sub>1</sub> 和效应 E<sub>2</sub> 指向同一位置（Same Location）：

- 以下全部成立：

  - E<sub>1</sub> 是具有有效物理地址的效应。

  - E<sub>1</sub> 不是标签内存效应。

  - E<sub>1</sub> 和 E<sub>2</sub> 指向同一物理地址。

  - E<sub>2</sub> 是具有有效物理地址的效应。

  - E<sub>2</sub> 不是标签内存效应。

- 以下全部成立：

  - E<sub>1</sub> 是标签内存效应。

  - E<sub>1</sub> 和 E<sub>2</sub> 指向同一物理地址。

  - E<sub>2</sub> 是标签内存效应。

同一缓存行  
如果满足以下条件，则效应 E<sub>1</sub> 和效应 E<sub>2</sub> 位于同一缓存行（Same Cache Line）：

- E<sub>1</sub> 和 E<sub>2</sub> 是内存效应、DC CVAU 效应或 IC 效应。

- E<sub>1</sub> 和 E<sub>2</sub> 指向的 PA 按 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-2-Cache-identification?lang=en#chdhhajd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-2-Cache-identification?lang=en#chdhhajd">缓存识别</a>一节的规定位于同一缓存行上。

成功的读-改-写对  
如果以下全部成立，则两个效应 E<sub>1</sub> 和 E<sub>2</sub> 构成一个成功的读-改-写对（Successful Read-Modify-Write pair）：

- E<sub>1</sub> 是内存读取效应。

- E<sub>2</sub> 是内存写入效应。

- E<sub>1</sub> 和 E<sub>2</sub> 指向同一位置。

- 以下之一成立：

  - E<sub>1</sub> 和 E<sub>2</sub> 由同一条原子指令产生。

  - E<sub>1</sub> 和 E<sub>2</sub> 由同一对成功的 Load-Exclusive/Store-Exclusive 指令产生。

<span id="chdfbjic">读取自内存</span>  
*读取自内存（Reads-from-memory）*关系将指向同一<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location">位置</a>的内存读取效应与写入效应配对，使得在程序的执行中每个内存读取效应恰好与一个内存写入效应配对。当且仅当 E<sub>1</sub> 和 E<sub>2</sub> 指向同一位置且 E<sub>2</sub> 从 E<sub>1</sub> 获取其数据时，内存读取效应 E<sub>2</sub> 读取自内存内存写入效应 E<sub>1</sub>。

<span id="chdihcfb">一致性顺序</span>  
存在一个按位置划分的*一致性顺序（Coherence order）*关系，对指向该位置的所有内存写入效应提供一个全序，以初始值的一个概念性内存写入效应开始。某个<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location">位置</a>的一致性顺序表示指向该<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location">位置</a>的内存写入效应到达内存的顺序。

本地寄存器读取后继  
如果以下全部成立，则效应 E<sub>2</sub> 是效应 E<sub>1</sub> 的本地寄存器读取后继（Local register read successor）：

- E<sub>1</sub> 是寄存器写入效应。

- E<sub>1</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

- E<sub>1</sub> 和 E<sub>2</sub> 指向同一寄存器。

- 并非以下全部成立：

  - E<sub>1</sub> 在程序顺序上位于 E<sub>3</sub> 之前。

  - E<sub>1</sub> 和 E<sub>3</sub> 指向同一寄存器。

  - E<sub>3</sub> 是寄存器写入效应。

  - E<sub>3</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - E<sub>3</sub> 和 E<sub>2</sub> 指向同一寄存器。

- E<sub>2</sub> 是寄存器读取效应。

<span id="chdiecja">本地内存读取后继</span>  
如果以下全部成立，则效应 E<sub>2</sub> 是效应 E<sub>1</sub> 的本地内存读取后继（Local memory read successor）：

- E<sub>1</sub> 是内存写入效应。

- E<sub>1</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

- E<sub>1</sub> 和 E<sub>2</sub> 指向同一位置。

- E<sub>2</sub> 是内存读取效应。

- 不存在与 E<sub>1</sub> 指向同一位置的内存写入效应 E<sub>3</sub>，使得 E<sub>1</sub> 在程序顺序上位于 E<sub>3</sub> 之前且 E<sub>3</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

<span id="chdggbgd">本地内存写入后继</span>  
如果以下之一成立，则效应 E<sub>2</sub> 是效应 E<sub>1</sub> 的本地内存写入后继（Local memory write successor）：

- 以下全部成立：

  - 以下之一成立：

    - E<sub>1</sub> 是显式内存效应。

    - E<sub>1</sub> 是隐式标签内存读取效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - E<sub>1</sub> 和 E<sub>2</sub> 指向同一位置。

  - E<sub>2</sub> 是显式内存写入效应。

- 以下全部成立：

  - E<sub>1</sub> 是隐式 TTD 内存读取效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - E<sub>1</sub> 和 E<sub>2</sub> 指向同一位置。

  - 以下之一成立：

    - E<sub>2</sub> 是显式内存写入效应。

    - E<sub>2</sub> 是隐式 TTD 内存写入效应。

<span id="chddhccb">一致性先于、一致性后于</span>  
如果内存写入效应 E<sub>1</sub> 在该<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location">位置</a>的一致性顺序中排在 E<sub>2</sub> 之前，则 E<sub>1</sub> 一致性先于（Coherence-before）指向同一<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location">位置</a>的内存写入效应 E<sub>2</sub>。

如果内存读取效应 E<sub>1</sub> 读取自内存某个内存写入效应 E<sub>3</sub>，且 E<sub>3</sub> 一致性先于 E<sub>2</sub>，则 E<sub>1</sub> 一致性先于指向同一<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location">位置</a>的内存写入效应 E<sub>2</sub>。

如果 E<sub>1</sub> 一致性先于 E<sub>2</sub>，则效应 E<sub>2</sub> 一致性后于（Coherence-after）效应 E<sub>1</sub>。

TLBI 先于、TLBI 后于  
对于两个效应 E<sub>1</sub> 和 E<sub>2</sub>，当且仅当以下全部成立：

- E<sub>1</sub> 是已完成 TLBI 效应。

- E<sub>2</sub> 是隐式 TTD 内存读取效应。

- E<sub>2</sub> 位于 E<sub>1</sub> 的无效化范围内。

则以下之一且仅之一成立：

- E<sub>1</sub> TLBI 后于（TLBI-after）E<sub>2</sub>（等价地，E<sub>2</sub> TLBI 先于（TLBI-before）E<sub>1</sub>），或

- E<sub>2</sub> TLBI 后于 E<sub>1</sub>（等价地，E<sub>1</sub> TLBI 先于 E<sub>2</sub>）。

> #### Note
>
> TLBI-after 关系枚举所有可能的对 (E<sub>1</sub>,E<sub>2</sub>)，其中 E<sub>1</sub> 是 TLBI 效应，E<sub>2</sub> 是隐式 TTD 内存读取效应且 E<sub>2</sub> 位于 E<sub>1</sub> 的无效化范围内，并且 TLBI-after 关系是非对称的。

DC 先于、DC 后于  
对于两个效应 E<sub>1</sub> 和 E<sub>2</sub>，如果以下全部成立：

- E<sub>1</sub> 是 DC CVAU 效应。

- E<sub>2</sub> 是显式内存写入效应。

- E<sub>1</sub> 和 E<sub>2</sub> 位于同一缓存行。

则以下之一成立：

- E<sub>1</sub> DC 后于（DC-after）E<sub>2</sub>（等价地，E<sub>2</sub> DC 先于（DC-before）E<sub>1</sub>），或

- E<sub>2</sub> DC 后于 E<sub>1</sub>（等价地，E<sub>1</sub> DC 先于 E<sub>2</sub>）。

> #### Note
>
> DC-after 关系枚举所有可能的对 (E<sub>1</sub>, E<sub>2</sub>)，其中 E<sub>1</sub> 是 DC CVAU 效应，E<sub>2</sub> 是显式内存写入效应且 E<sub>1</sub> 和 E<sub>2</sub> 位于同一缓存行，并且 DC-after 关系是非对称的。

IC 先于、IC 后于  
对于两个效应 E<sub>1</sub> 和 E<sub>2</sub>，当且仅当以下全部成立：

- E<sub>1</sub> 是已完成的 IC 效应。

- E<sub>2</sub> 是隐式指令内存读取效应。

- E<sub>1</sub> 和 E<sub>2</sub> 位于同一缓存行。

则以下之一且仅之一成立：

- E<sub>1</sub> IC 后于（IC-after）E<sub>2</sub>（等价地，E<sub>2</sub> IC 先于（IC-before）E<sub>1</sub>），或

- E<sub>2</sub> IC 后于 E<sub>1</sub>（等价地，E<sub>1</sub> IC 先于 E<sub>2</sub>）。

> #### Note
>
> IC-after 关系枚举所有可能的对 (E<sub>1</sub>,E<sub>2</sub>)，其中 E<sub>1</sub> 是已完成的 IC 效应，E<sub>2</sub> 是隐式指令内存读取效应且 E<sub>1</sub> 和 E<sub>2</sub> 位于同一缓存行，并且 IC-after 关系是非对称的。

单拷贝原子分组  
*单拷贝原子分组（single-copy-atomic grouping）*汇集由同一条指令产生的显式内存效应，条件是架构要求这些显式内存效应按 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-2-Atomicity-in-the-Arm-architecture/-B2-2-1-Requirements-for-single-copy-atomicity?lang=en#chddcbcc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-2-Atomicity-in-the-Arm-architecture/-B2-2-1-Requirements-for-single-copy-atomicity?lang=en#chddcbcc">单拷贝原子性的要求</a>中的定义是单拷贝原子的。例如，一条对齐的 STRH 指令产生两个位于同一单拷贝原子分组中的显式内存写入效应。

成功的读-改-写对的原子性  
对于两个效应 E<sub>1</sub> 和 E<sub>2</sub>，如果以下全部成立：

- E<sub>1</sub> 和 E<sub>2</sub> 构成一个成功的读-改-写对。

- 存在一个显式内存写入效应 E<sub>3</sub>。

- 并非以下全部成立：

  - E<sub>1</sub> 是显式内存效应。

  - E<sub>1</sub> 和 E<sub>3</sub> 来自同一处理单元（PE）。

  - E<sub>2</sub> 是显式内存效应。

  - E<sub>2</sub> 和 E<sub>3</sub> 来自同一处理单元。

则不存在 E<sub>1</sub> 一致性先于 E<sub>3</sub> 且 E<sub>3</sub> 一致性先于 E<sub>2</sub> 的情况。

###### B2.3.1.1 一致性公理

本节列出适用于由同一观察者产生的、指向同一位置的内存效应的架构要求。

*读取自内存要求*  
如果以下之一成立，则架构上禁止 E<sub>1</sub> 读取自内存 E<sub>2</sub>：

- 以下全部成立：

  - E<sub>1</sub> 是显式内存读取效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - E<sub>1</sub> 和 E<sub>2</sub> 指向同一位置。

  - E<sub>2</sub> 是显式内存写入效应。

- 以下全部成立：

  - E<sub>1</sub> 是显式内存读取效应。

  - E<sub>1</sub> 和 E<sub>2</sub> 构成一个成功的读-改-写对。

  - E<sub>2</sub> 是显式内存写入效应。

- 以下全部成立：

  - E<sub>1</sub> 是隐式标签内存读取效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - E<sub>1</sub> 和 E<sub>2</sub> 指向同一位置。

  - E<sub>2</sub> 是显式标签内存写入效应。

*一致性先于要求*  
如果以下之一成立，则架构上禁止 E<sub>2</sub> 一致性先于 E<sub>1</sub>：

- 以下全部成立：

  - E<sub>1</sub> 是显式内存写入效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - E<sub>1</sub> 和 E<sub>2</sub> 指向同一位置。

  - E<sub>2</sub> 是显式内存读取效应。

- 以下全部成立：

  - E<sub>1</sub> 是显式标签内存写入效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - E<sub>1</sub> 和 E<sub>2</sub> 指向同一位置。

  - E<sub>2</sub> 是隐式标签内存读取效应。

- 以下全部成立：

  - E<sub>1</sub> 是显式内存写入效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - E<sub>1</sub> 和 E<sub>2</sub> 指向同一位置。

  - E<sub>2</sub> 是显式内存写入效应。

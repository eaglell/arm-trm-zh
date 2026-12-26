##### ​B2.10.2 Device 内存

##### B2.10.2 Device 内存

Device 内存类型属性定义了这样的内存位置：对该位置的访问可能引起副作用，或加载返回的值可能随所执行加载次数的不同而变化。通常，Device 内存属性用于内存映射外设及类似位置。

Armv8 Device 内存的属性包括：

Gathering（聚集）  
以 G 或 nG 标识，参见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-2-Device-memory?lang=en#chdihfja" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-2-Device-memory?lang=en#chdihfja">Gathering</a>。

Reordering（重排序）  
以 R 或 nR 标识，参见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-2-Device-memory?lang=en#chdibdaj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-2-Device-memory?lang=en#chdibdaj">Reordering</a>。

Early Write Acknowledgement（提前写确认）  
以 E 或 nE 标识，参见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-2-Device-memory?lang=en#chdeaeaj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-2-Device-memory?lang=en#chdeaeaj">Early Write Acknowledgement</a>。

Armv8 的 Device 内存类型包括：

Device-nGnRnE  
Device 非 Gathering、非 Reordering、无 Early Write Acknowledgement。

等同于架构早期版本中的 Strongly-ordered（强排序）内存类型。

Device-nGnRE  
Device 非 Gathering、非 Reordering、Early Write Acknowledgement。

等同于架构早期版本中的 Device 内存类型。

Device-nGRE  
Device 非 Gathering、Reordering、Early Write Acknowledgement。

Armv8 将该内存类型添加到架构早期版本的转换表格式中。

Device-GRE  
Device Gathering、Reordering、Early Write Acknowledgement。

Armv8 将该内存类型添加到架构早期版本的转换表格式中。Device-GRE 内存具有最少的约束。其行为类似于 Normal 内存，但限制是禁止对 Device-GRE 内存进行<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#chdjdihi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#chdjdihi">Speculative</a>（推测）访问。

这些统称为*任意 Device 内存类型*（any Device memory type）。沿列表向下，各内存类型被描述为变得*更弱*（weaker）；相反，沿列表向上，各内存类型被描述为变得*更强*（stronger）。

> #### 注
>
> - 如类型列表所示，这些附加属性是分层级的。例如，允许 Gathering 的内存位置必须也允许 Reordering 和 Early Write Acknowledgement。
>
> - 架构不要求实现区分这些内存类型中的每一个，Arm 也认识到并非所有实现都会这样做。描述各属性的小节描述了该属性的实现规则。

所有这些内存类型都具有以下属性：

- 不允许对具有任何 Device 内存属性的任何内存位置进行 Speculative 数据访问。这意味着对任意 Device 内存类型的每次内存访问都必须是程序简单顺序执行所能产生的那种访问。

  以下例外适用：

  - 由 SIMD 和浮点指令产生的读取可以访问该指令未显式访问的字节，前提是被访问的字节位于一个按 16 字节对齐的 16 字节窗口内，且该窗口包含至少一个被该指令显式访问的字节。

  - 对于由 SVE 无谓词（unpredicated）加载指令执行的读取（包括硬件推测），以下均成立：

    - 对于任何按 64 字节对齐且包含至少 1 个被该指令显式访问的字节的 64 字节窗口，该窗口中的任何字节都可以被该指令访问。

    - 该指令访问的所有字节都将位于一个按 64 字节对齐且包含至少 1 个被该指令显式访问的字节的 64 字节窗口内。

  - 对于由 SVE 带谓词（predicated）的非 non-temporal 加载指令执行的读取（包括硬件推测），以下均成立：

    - 对于任何按 64 字节对齐且包含至少 1 个被该指令的*活动元素*（Active element）显式访问的字节的 64 字节窗口，该窗口中的任何字节都可以被该指令访问。

    - 该指令访问的所有字节都将位于一个按 64 字节对齐且包含至少 1 个被该指令的*活动元素*显式访问的字节的 64 字节窗口内。

  - 对于由 SVE 带谓词的 non-temporal 加载指令从具有 Gathering 属性的内存位置执行的读取（包括硬件推测），以下均成立：

    - 对于任何按 128 字节对齐且包含至少 1 个被该指令的*活动元素*显式访问的字节的 128 字节窗口，该窗口中的任何字节都可以被该指令访问。

    - 该指令访问的所有字节都位于一个按 128 字节对齐且包含至少 1 个被该指令的*活动元素*显式访问的字节的 128 字节窗口内。

  - 架构允许 Memory Copy 和 Memory Set 的 `CPY*` 指令对任何内存位置执行推测读取（即使是被标记为 Device 的位置），只要该位置位于范围 \[Xs\] 到 \[Xs+Xn-1\] 之内的某个位置的按 64 字节对齐的 64 字节数量内。

  - 对于具有 Gathering 属性的 Device 内存，`LDNP` 指令产生的读取被允许访问该指令未显式访问的字节，前提是被访问的字节位于一个按 128 字节对齐的 128 字节窗口内，且该窗口包含至少一个被该指令显式访问的字节。

  - 当加载或存储指令执行一系列内存访问（而非单拷贝原子性规则中定义的单次单拷贝原子访问）时，这些访问可能因执行该加载或存储指令而发生多次。参见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-2-Atomicity-in-the-Arm-architecture/-B2-2-2-Properties-of-single-copy-atomic-accesses?lang=en#chdhgeie" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-2-Atomicity-in-the-Arm-architecture/-B2-2-2-Properties-of-single-copy-atomic-accesses?lang=en#chdhgeie">单拷贝原子访问的性质</a>。

  - 如果满足访问该 Device 位置的所有其他要求，则未通过指针认证检查且从 Device 内存位置加载的 LDRAA 或 LDRAB 指令被允许对该位置引起一次读取访问。

  > #### 注
  >
  > - 如 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-2-Atomicity-in-the-Arm-architecture?lang=en#chdhfcde" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-2-Atomicity-in-the-Arm-architecture?lang=en#chdhfcde">Arm 架构中的原子性</a>所述，生成一系列访问的指令可能因在访问序列期间发生异常而被放弃。从异常返回时，该指令将重新执行，因此一个或多个内存位置可能被访问多次。这可能导致对程序仅定义单次访问的位置进行重复访问。因此，Arm 强烈建议不要以单条跨越转换粒度边界或可能以其他方式导致部分访问被中止的指令来执行对 Device 内存的访问。
  >
  > - 对所有内存类型，均禁止对其他观察者可见的写推测。

- 对具有任意 Device 内存类型的内存位置的显式内存写效应在有限时间内完成。

- 如果从具有 Device 内存类型的内存位置读取将返回的值在没有观察者的显式内存写效应的情况下发生了变化，则该变化也必须在有限时间内被系统中所有观察者全局观察到。这种变化可能发生在保存状态信息的外设位置。

- 对内存位置的数据访问对系统中的所有观察者都是一致的，因此被视为 Outer Shareable。

- 具有任何 Device 内存属性的内存位置不能被分配到缓存中。

- 对具有任何 Device 内存属性的内存位置的显式内存写效应必须在有限时间内到达该地址在内存系统中的端点。对同一位置的两个 Device 内存类型的显式内存写效应在到达端点之前可能被聚集（gather）。

  有关聚集要求的更多信息，另见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-1-Gathering-between-Memory-Effects?lang=en#sec_gathering_between_memory_effects" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-1-Gathering-between-Memory-Effects?lang=en#sec_gathering_between_memory_effects">内存效应之间的聚集</a>。

- 如果内存位置不支持非对齐内存访问，则对该内存位置的非对齐访问将在将该位置定义为 Device 的第一级转换处产生对齐故障（Alignment fault）。

- 如果内存位置支持非对齐内存访问，且该内存位置被标记为 Device，则对该内存位置的非对齐访问是否在将该位置定义为 Device 的第一级转换处产生对齐故障是 <span class="small">IMPLEMENTATION DEFINED</span> 的。

- 除非内存位置还被标记为对所有异常级别均为 execute-never（永不执行），否则硬件不会阻止从具有任何 Device 内存属性的内存位置进行推测取指。

  > #### 注
  >
  > 这意味着，为了阻止从具有 Device 内存属性的内存位置进行推测取指，任何被赋予任意 Device 内存类型的位置还必须被标记为对所有异常级别均为 execute-never。未将具有任何 Device 内存属性的内存位置标记为对所有异常级别均为 execute-never 是一个编程错误。

<!-- -->

> #### 注
>
> 在 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TGE == 1 且 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.DC == 0 的系统中，在 EL1&0 转换机制（translation regime）下，因所有位置都被视为 Device 而导致的任何对齐故障都是第一级转换处的故障。这会使 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-45-ESR-EL2--Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_esr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-45-ESR-EL2--Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_esr_el2">ESR_EL2</a>.ISS\[24\] 为 0。

另见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-3-Memory-access-restrictions?lang=en#chdhhjfd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-3-Memory-access-restrictions?lang=en#chdhhjfd">内存访问限制</a>。

转换表遍历的内存类型不能在 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a> 内定义为任何 Device 内存类型。对于 EL1&0 转换机制，第 1 阶段转换表遍历期间所做的内存访问要经过第 2 阶段转换，而由于这第二阶段转换，来自第 1 阶段转换表遍历的访问可能是对具有任意 Device 内存类型的内存位置进行的。这些访问可能是推测进行的。当 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.PTW 位的值为 1 时，如果第 1 阶段转换表遍历是对任意 Device 内存类型进行的，则会产生第 2 阶段权限故障（Permission fault）。

> #### 注
>
> 一般来说，对任意 Device 内存类型进行转换表遍历是编程错误的结果。

对于从具有 Device 属性且未针对当前异常级别标记为 execute-never 的内存位置取指，实现可以：

- 将该取指视为对具有 Normal Non-cacheable 属性的内存位置的取指。

- 产生权限故障。

###### B2.10.2.1 Gathering

在 Device 内存属性中：

G  
表示该位置具有 Gathering 属性。

nG  
表示该位置不具有 Gathering 属性，即它是非 Gathering 的。

对于具有 Gathering 属性的内存类型，只要遵循内存位置的排序和一致性规则，<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-1-Gathering-between-Memory-Effects?lang=en#sec_gathering_between_memory_effects" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-1-Gathering-between-Memory-Effects?lang=en#sec_gathering_between_memory_effects">内存效应之间的聚集</a>中描述的任何行为都是允许的。

对于具有非 Gathering 属性的内存类型，只要满足必要的要求，<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-1-Gathering-between-Memory-Effects?lang=en#sec_gathering_between_memory_effects" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-1-Gathering-between-Memory-Effects?lang=en#sec_gathering_between_memory_effects">内存效应之间的聚集</a>中描述的行为均不被允许。因此：

- 所执行的内存访问的数目与程序简单顺序执行将产生的数目一致。

- 所有访问都以其单拷贝原子大小进行，但不要求 PE 之外的内存系统能够识别产生多个单拷贝原子访问的多寄存器加载/存储指令所访问的单拷贝原子大小。参见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-2-Device-memory?lang=en#chdehdac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-2-Device-memory?lang=en#chdehdac">访问 Device 内存的多寄存器加载与存储</a>。

有关聚集要求的更多信息，另见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-1-Gathering-between-Memory-Effects?lang=en#sec_gathering_between_memory_effects" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-1-Gathering-between-Memory-Effects?lang=en#sec_gathering_between_memory_effects">内存效应之间的聚集</a>。

允许实现以符合非 Gathering 属性所指定要求的方式执行具有 Gathering 属性的访问。

不允许实现以符合 Gathering 属性所允许的松弛的方式执行具有非 Gathering 属性的访问。

###### B2.10.2.2 Reordering

在 Device 内存属性中：

R  
表示该位置具有 Reordering 属性。对该位置的访问可以在与适用于 Normal Non-cacheable 内存访问相同的规则内被重排序。所有具有 Reordering 属性的内存类型都具有与 Normal Non-cacheable 内存访问相同的排序规则，参见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-7-Ordering-relations?lang=en#beijgcdf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-7-Ordering-relations?lang=en#beijgcdf">排序关系</a>。

nR  
表示该位置不具有 Reordering 属性，即它是非 Reordering 的。

> #### 注
>
> 某些互连结构（如 PCIe）会执行非常有限的重排序，这对软件使用并不重要。禁止在这些互连上使用非 Reordering 内存类型超出了 Arm 架构的范围。

对于所有具有非 Reordering 属性的内存类型，到达由该外设定义的 <span class="small">IMPLEMENTATION DEFINED</span> 大小的单个外设的内存访问顺序，必须与程序简单顺序执行中出现的顺序相同。也就是说，这些访问按程序顺序出现。该排序适用于使用任何具有非 Reordering 属性的内存类型的所有访问。因此，如果对同一外设混合使用 Device-nGnRE 和 Device-nGnRnE 访问，它们按程序顺序发生。如果内存访问不是针对外设的，则该属性不施加任何限制。

> #### 注
>
> - 单个外设的 <span class="small">IMPLEMENTATION DEFINED</span> 大小与外设到达顺序（Peripheral arrival order）所适用的相同。
>
> - Arm 架构仅定义程序员可见的行为。因此，如果程序员无法判断是否发生了重排序，就可以执行重排序。
>
> - 架构只要求非 Reordering 性质适用于对 <span class="small">IMPLEMENTATION DEFINED</span> 大小的单个内存映射外设的访问到达顺序，而不要求对 SDRAM 内存访问的观察顺序产生影响。因此，作为内存模型形式定义的一部分，非 Reordering 属性对 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-7-Ordering-relations?lang=en#beijgcdf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-7-Ordering-relations?lang=en#beijgcdf">排序关系</a>中描述的不同位置访问之间的排序关系没有影响。它确实对 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-2-Completion-and-endpoint-ordering?lang=en#beibeejj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-2-Completion-and-endpoint-ordering?lang=en#beibeejj">外设到达顺序</a>中描述的外设到达顺序有影响。
>
> - 如果同一内存位置以不同别名和不同属性值映射，这些就是一种不匹配属性。不同的属性可以是：
>
>   - 不同的 Reordering 属性值。
>
>   - 不同的 Device 内存属性值。
>
>   - 当实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs">FEAT_XS</a> 时，不同的 XS 属性值。
>
> <!-- -->
>
> 有关以不匹配属性访问内存的影响的信息，另见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-11-Mismatched-memory-attributes?lang=en#chdghffd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-11-Mismatched-memory-attributes?lang=en#chdghffd">不匹配的内存属性</a>。

实现：

- 允许以符合非 Reordering 属性所指定要求的方式执行具有 Reordering 属性的访问。

- 不允许以符合 Reordering 属性所允许的松弛的方式执行具有非 Reordering 属性的访问。

除适用于 Normal 内存的排序之外，非 Reordering 属性不要求以下之间的任何附加排序：

- 对一个具有非 Reordering 属性的物理地址的访问与对一个具有 Reordering 属性的不同物理地址的访问之间。

- 对一个具有非 Reordering 属性的物理地址的访问与对一个 Normal 内存的不同物理地址的访问之间。

- 具有非 Reordering 属性的访问与对不同 <span class="small">IMPLEMENTATION DEFINED</span> 大小外设的访问之间。

非 Reordering 属性对缓存维护指令的排序没有影响，即使指令中指定的内存位置具有非 Reordering 属性。

非 Reordering 属性对由 Memory Copy 和 Memory Set 指令引起的内存访问没有影响。

###### B2.10.2.3 Early Write Acknowledgement

在 Device 内存属性中：

E  
表示该位置具有 Early Write Acknowledgement 属性。

nE  
表示该位置具有 No Early Write Acknowledgement 属性。

如果为 Device 内存位置赋予了 No Early Write Acknowledgement 属性：

- 对于 PE 所运行的系统架构要求写确认来自端点的内存系统端点，可以保证：

  - 只有写访问的端点返回该访问的写确认。

  - 内存系统中没有更早的点返回写确认。

- 对于 PE 所运行的系统架构不要求写确认来自端点的内存系统端点，写确认不要求来自端点。

> #### 注
>
> 对被赋予 No Early Write Acknowledgement 属性的 Device 内存位置的写，不应在未赋予该属性的相同位置的同等写不产生中止的任何情况下产生中止。

这意味着，如果系统架构有此要求，则由执行写操作的 PE 所执行的 `DSB` 屏障指令，只有在对 No Early Write Acknowledgement <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location">位置</a>（Location）的写到达其在内存系统中的端点之后才会完成。

外设是要求写确认来自端点的系统端点的一个例子。

> #### 注
>
> - Early Write Acknowledgement 属性只影响端点确认从何处返回，不影响访问之间到达端点的顺序，后者由 Device Reordering 属性或使用屏障建立的顺序决定。
>
> - 要求端点写确认的物理内存映射区域超出了 Arm 架构定义的范围，必须作为 PE 所运行的系统架构的一部分来定义。特别是，按 PCIe 配置写处理的内存区域预期支持来自端点的写确认。
>
> - Arm 认识到，并非物理内存映射的所有区域都能支持来自端点的写确认。特别是，Arm 预期按 PCIe posted write（发布写）处理的内存区域将不支持来自端点的写确认。
>
> - 为了获得最大的软件兼容性，Arm 强烈建议，所有标准软件驱动预期通过使用 `DSB` 指令来确定写已到达其端点的外设，都应放置在物理内存映射中支持来自端点写确认的区域。

###### B2.10.2.4 访问 Device 内存的多寄存器加载与存储

对于加载或存储多个通用寄存器并为该加载或存储产生多个单拷贝原子访问的所有指令，不要求 PE 之外的内存系统能够识别这些加载或存储指令所访问的单拷贝原子大小。

对于加载或存储一个或多个 Advanced SIMD&FP 或 SVE 寄存器并为该加载或存储产生多个单拷贝原子访问的所有指令，即使是对任意类型 Device 内存的访问，也不要求 PE 之外的内存系统能够识别这些加载或存储指令所访问的单拷贝原子大小。

架构允许，加载或存储多个通用寄存器或 SIMD 和浮点寄存器的指令的非推测执行可能导致对同一地址的重复访问，即使所产生的访问是对任意类型 Device 内存的。

###### B2.10.2.5 访问 Device 内存的 SVE 加载与存储

<div class="documents-inline-definition-list">

R <sub>XLLJZ</sub>  
<div id="xlljz">

适用于 Advanced SIMD 和浮点加载/存储指令对 Device 内存访问的所有规则，都适用于 SVE 加载/存储指令对 Device 内存的访问。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YHWJT</sub>  
<div id="yhwjt">

附加规则适用于 SVE 加载/存储指令对 Device 内存的访问。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NYMWH</sub>  
<div id="nymwh">

当执行 SVE 向量预取指令时，保证任何由此产生的读内存（Read Memory）不会访问 Device 内存。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SBHLD</sub>  
<div id="sbhld">

当执行 SVE Non-fault 向量加载时，或当 First-fault 加载中除*首个活动元素*（First active element）之外的任何元素试图访问 Device 内存时，所产生的读内存将不会访问 Device 内存。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TMVNR</sub>  
<div id="tmvnr">

当执行 SVE Non-fault 向量加载指令时，任何*活动元素*访问 Device 内存的尝试行为如下：

- 如果该位置位于 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babifjhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babifjhi">常规内存</a>（Conventional memory）中，它是否被抑制并在 FFR 中报告是 <span class="small">IMPLEMENTATION DEFINED</span> 的。

- 否则，它将被抑制并在 FFR 中报告。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SFBKQ</sub>  
<div id="sfbkq">

当执行 SVE First-fault 向量加载指令时，为*首个活动元素*执行的任何读内存都可以访问 Device 内存。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BHNQN</sub>  
<div id="bhnqn">

当执行 SVE First-fault 向量加载指令时，除*首个活动元素*之外的任何*活动元素*访问 Device 内存的尝试行为如下：

- 如果该位置位于 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babifjhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babifjhi">常规内存</a>中，它是否被抑制并在 FFR 中报告是 <span class="small">IMPLEMENTATION DEFINED</span> 的。

- 否则，它将被抑制并在 FFR 中报告。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QBLMZ</sub>  
<div id="qblmz">

SVE 加载或存储指令对 Device 内存的任何访问都被松弛，使其可能表现为：

- 该内存具有 Gathering 属性，无论 nG 属性配置的值如何。

- 该内存具有 Reordering 属性，无论 nR 属性配置的值如何。

- 该内存具有 Early Acknowledgment 属性，无论 nE 属性配置的值如何。

属性是否被归类为不匹配，严格由从转换表项导出的内存属性决定。

</div>

</div>

###### B2.10.2.6 访问 Device 内存的 Streaming SVE 模式加载与存储

<div class="documents-inline-definition-list">

R <sub>XHFBX</sub>  
<div id="xhfbx">

当 PE 处于 *Streaming SVE 模式*且 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_fa64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_fa64">FEAT_SME_FA64</a> 未实现或未在当前异常级别启用时，Advanced SIMD&FP 加载/存储指令对 Device 内存的任何访问都被松弛，使其可能表现为：

- Gathering 属性为 1，无论 nG 属性配置的值如何。

- Reordering 属性为 1，无论 nR 属性配置的值如何。

- Early Acknowledgement 属性为 1，无论 nE 属性配置的值如何。

属性是否被归类为不匹配，严格由从转换表项导出的内存属性决定。

另见：

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1">Streaming SVE 模式</a>。

</div>

</div>

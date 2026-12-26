##### ​B2.2.5 指令的并发修改与执行（CMODX）

##### B2.2.5 指令的并发修改与执行（CMODX）

Arm 架构限制了一个执行线程在被另一个执行线程修改的同时、无需显式同步即可执行的指令集合。

指令的并发修改与执行可能导致所得指令表现得像在同一异常级别可执行的任何可能的指令序列。然而，如果修改之前和修改之后的指令都是 `ADR`、`ADRP`、`B`、`B.cond`、`BL`、`BRK`、`CB<cc>`、`CBB<cc>`、`CBH<cc>`、`CBNZ`、`CBZ`、`HVC`、`ISB`、`MOVK`、`MOVN`、`MOVZ`、`NOP`、`SMC`、`SVC`、`TBNZ`、`TBZ`、`TRCIT` 或 `UDF` 之一，则行为更为受限。

较为受限的行为是：架构保证正被并发修改和执行的指令的行为与以下二者之一的执行相一致：

- 最初取指的那条指令。

- 对修改后指令的一次取指。

当较为受限行为的情形不适用时，为避免 <span class="small">UNPREDICTABLE</span> 或 <span class="small">CONSTRAINED UNPREDICTABLE</span> 行为，指令修改在执行之前必须被显式同步。所需的同步如下：

1.  当一个 PE 正在修改某条指令时，不得有任何 PE 正在执行该指令。

2.  为确保修改后的指令是可观察的，正在写入这些指令的 PE 必须发出以下指令和操作序列：

        ; Coherency example for data and instruction accesses within the same Inner Shareable domain.
        ; enter this code with <Wt> containing a new 32-bit instruction,
        ; to be held in Cacheable space at a location pointed to by Xn.
                STR Wt, [Xn]
                DC CVAU, Xn                 ; Clean data cache by VA to point of unification (PoU)
                DSB ISH                     ; Ensure visibility of the data cleaned from cache
                IC IVAU, Xn                 ; Invalidate instruction cache by VA to PoU
                DSB ISH

    > #### Note
    >
    > - 如果内存区域为 Non-cacheable 或 Write-Through Cacheable，则不需要 `DC CVAU` 操作。
    >
    > - 如果物理内存的内容在不同映射之间有所不同，那么改变 VA 到 PA 的映射可能导致指令被一个 PE 并发修改而被另一个 PE 执行。如果这些修改所影响的指令不属于上述列出的可接受修改的指令，则必须使用同步来避免 <span class="small">UNPREDICTABLE</span> 或 <span class="small">CONSTRAINED UNPREDICTABLE</span> 行为。
    >
    > - 在多处理器系统中，`DC CVAU` 和 `IC IVAU` 会被广播到运行此序列的 PE 的内部可共享域（Inner Shareable domain）中的所有 PE。

3.  当修改后的指令可观察时，每个正在执行修改后指令的 PE 必须执行一条 `ISB` 或执行一次上下文同步事件（context synchronization event），以确保执行的是修改后的指令：

                 ISB                              ; Synchronize fetched instruction stream

> #### Note
>
> 就 CMODX 行为而言，如果内存写效应 E<sub>2</sub> 向位置（Location）L 写入的值，与在 L 的一致性顺序中早于 E<sub>2</sub> 的最新内存写效应 E<sub>1</sub> 写入 L 的值相同，则不视为对位置 L 处指令的修改。

关于所需同步操作的更多信息，参见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-7-Caches-and-memory-hierarchy/-B2-7-4-Implication-of-caches-for-the-application-programmer?lang=en#chdjdajf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-7-Caches-and-memory-hierarchy/-B2-7-4-Implication-of-caches-for-the-application-programmer?lang=en#chdjdajf">数据访问与指令访问之间的同步与一致性问题</a>。

关于由指令取指引起的内存访问的信息，参见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-7-Ordering-relations?lang=en#beijgcdf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-7-Ordering-relations?lang=en#beijgcdf">排序关系</a>。

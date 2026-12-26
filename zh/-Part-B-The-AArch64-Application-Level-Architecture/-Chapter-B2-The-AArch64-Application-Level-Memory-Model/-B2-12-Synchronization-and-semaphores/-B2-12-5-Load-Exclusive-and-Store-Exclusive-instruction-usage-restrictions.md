##### ​B2.12.5 Load-Exclusive 与 Store-Exclusive 指令使用限制

##### B2.12.5 Load-Exclusive 与 Store-Exclusive 指令使用限制

Load-Exclusive 和 Store-Exclusive 指令旨在一起成对工作，例如一个 `LDXP`/`STXP` 对或一个 `LDXR/STXR` 对，作为只包含单个 Load-Exclusive 与 Store-Exclusive 对的循环的一部分执行。为支持这些功能的不同实现，软件必须遵循此处给出的说明和限制。

以下说明描述了 `LoadExcl`/`StoreExcl` 指令对的使用，以表示使用 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores?lang=en#tbl_chddchab" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores?lang=en#tbl_chddchab">表 B2-2</a> 中所示的任何 Load-Exclusive/Store-Exclusive 指令对。在此上下文中，一个 `LoadExcl`/`StoreExcl` 对包含同一执行线程中的两条指令：

- 独占机制为每个被执行的 PE 线程支持单个未完成的独占访问。架构利用了这一点，即在 <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-236-IsExclusiveLocal?lang=en#asl_func_isexclusivelocal_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-236-IsExclusiveLocal?lang=en#asl_func_isexclusivelocal_3"><code>IsExclusiveLocal</code></a>`()` 函数中不要求进行地址或大小检查。如果 `StoreExcl` 的目标 VA 与同一执行线程中前一条 `LoadExcl` 指令的 VA 不同，行为可以是 <span class="small">CONSTRAINED UNPREDICTABLE</span> 的，具有以下行为：

  - `StoreExcl` 可能通过也可能失败，`StoreExcl` 返回的状态值为 <span class="small">UNKNOWN</span>，且该 PE 的本地监视器和全局监视器的状态为 <span class="small">UNKNOWN</span>。

    > #### Note
    >
    > 这意味着 `StoreExcl` 对某些地址不匹配的 `LoadExcl`/`StoreExcl` 对实例可能通过，而对其他地址不匹配的 `LoadExcl`/`StoreExcl` 对实例可能失败。

  - `LoadExcl` 访问的地址处以及 `StoreExcl` 访问的地址处的数据为 <span class="small">UNKNOWN</span>。

  这意味着软件只有当 `LoadExcl` 和 `StoreExcl` 以相同的 VA 执行时，才能依赖 `LoadExcl`/`StoreExcl` 对最终成功。

- Load-Exclusive 和 Store-Exclusive 指令的一种实现可以要求：在任何执行线程中，`StoreExcl` 指令的事务大小（transaction size）与该线程中执行的前一条 `LoadExcl` 指令的事务大小相同。如果 `StoreExcl` 指令的事务大小与同一执行线程中前一条 `LoadExcl` 指令的不同，行为可以是 <span class="small">CONSTRAINED UNPREDICTABLE</span> 的，具有以下行为：

  - `StoreExcl` 可能通过也可能失败，且 `StoreExcl` 返回的状态值为 <span class="small">UNKNOWN</span>。

    > #### Note
    >
    > 这意味着 `StoreExcl` 对某些事务大小不匹配的 `LoadExcl`/`StoreExcl` 对实例可能通过，而对其他事务大小不匹配的 `LoadExcl`/`StoreExcl` 对实例可能失败。

  - `LoadExcl`/`StoreExcl` 对所访问的地址处、大小为该对所用事务大小中较大者的数据块为 <span class="small">UNKNOWN</span>。

  这意味着软件只有当 `LoadExcl` 和 `StoreExcl` 具有相同的事务大小时，才能依赖 `LoadExcl`/`StoreExcl` 对最终成功。

- `LoadExcl` 和 `StoreExcl` 指令的一种实现可以要求：在任何执行线程中，`StoreExcl` 指令访问的寄存器数量与该线程中执行的前一条 `LoadExcl` 指令相同。如果 `StoreExcl` 指令访问的寄存器数量与同一执行线程中前一条 `LoadExcl` 指令的不同，行为是 <span class="small">CONSTRAINED UNPREDICTABLE</span> 的。因此，软件只有当它们访问相同数量的寄存器时，才能依赖 `LoadExcl/StoreExcl` 对最终成功。更多信息，参见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-5-Load-Exclusive-and-Store-Exclusive-instruction-usage-restrictions?lang=en#chdbachc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-5-Load-Exclusive-and-Store-Exclusive-instruction-usage-restrictions?lang=en#chdbachc"><span class="small">CONSTRAINED UNPREDICTABLE</span> 当 Load-Exclusive/Store-Exclusive 访问不同数量的寄存器时的行为</a>。

- Load-Exclusive 和 Store-Exclusive 指令的一种实现可以要求：在任何执行线程中，由 `StoreExcl` 指令引起的内存访问的 Tag Checked 属性与该线程中前一条 `LoadExcl` 指令进行的内存访问的 Tag Checked 属性相同，除非实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_store_only" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_store_only">FEAT_MTE_STORE_ONLY</a> 且前一条 `LoadExcl` 仅仅是由于启用了仅存储标签检查（Store-only Tag Checking）而未进行 Tag Checked。如果同一执行线程中由 `LoadExcl`/`StoreExcl` 对引起的内存访问的 Tag Checked 属性不兼容，行为可以是 <span class="small">CONSTRAINED UNPREDICTABLE</span> 的，具有以下行为：

  - `StoreExcl` 可能通过也可能失败，且 `StoreExcl` 返回的状态值为 <span class="small">UNKNOWN</span>。

    > #### Note
    >
    > 这意味着 `StoreExcl` 对此类 `LoadExcl`/`StoreExcl` 对的某些实例可能通过，而对其他实例可能失败。

  - `LoadExcl`/`StoreExcl` 对所访问地址处的数据为 <span class="small">UNKNOWN</span>。

  这意味着软件只有当以兼容的 Tag Checked 属性访问内存时，才能依赖 `LoadExcl`/`StoreExcl` 对最终成功。

- 如果未实现 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_lse" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_lse">FEAT_LSE</a>，则只有当软件对于单个执行线程内的任何 `LoadExcl`/`StoreExcl` 循环满足以下所有条件时，才保证 `LoadExcl`/`StoreExcl` 循环取得前向进展。如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_lse" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_lse">FEAT_LSE</a>，软件可以通过满足以下所有条件，使任何单个执行线程内的 `LoadExcl`/`StoreExcl` 循环取得前向进展的可能性最大化：

  1.  在 Load-Exclusive 与 Store-Exclusive 之间，没有显式内存效应、软件预取、直接或间接系统寄存器写入、地址转换指令、缓存或 TLB 维护指令、产生异常的指令、异常返回、`ISB` 屏障、`WFE*` 指令、`WFI*` 指令、`YIELD` 指令、`CLREX` 指令、进入或退出 Debug 状态、间接分支或带链接的分支（Branch with Link）指令。

  2.  在 Store-Exclusive 返回失败结果与重试相应的 Load-Exclusive 之间：

      - 没有向 Store-Exclusive 所访问的独占保留粒度（Exclusives reservation granule）内的任何地址的存储或 `PRFM` 或 `RPRFM` 指令。这包括这些地址的 VA 别名。

      - 没有向 Store-Exclusive 所访问的独占保留粒度内的任何地址的、使用与该地址不同 VA 别名的加载或预取。

      - 没有向任何其他地址的其他 Store-Exclusive 指令。

      - 没有直接或间接系统寄存器写入、地址转换指令、缓存或 TLB 维护指令、产生异常的指令、异常返回、间接分支或带链接的分支指令。

      - 所有加载和存储都指向大小不超过 512 字节的一块连续虚拟内存。

  只要这种清除不是系统性地重复，以致阻止至少一个正在访问该独占监视器的线程在有限时间内取得前向进展，独占监视器就可以在任何时候因与应用相关的原因以外的原因被清除。然而，如果另一个线程在紧凑循环中反复执行以下任何操作，则允许 `LoadExcl`/`StoreExcl` 循环不取得前向进展：

  - 向独占监视器所覆盖的 PA 执行存储。

  - 以向独占监视器所覆盖的 PA 写入的意图进行预取。

  - 对独占监视器所覆盖的 PA 执行数据缓存清理（clean）、数据缓存无效化（invalidate）或数据缓存清理并无效化指令。

  - 执行指令缓存全部无效化指令。

  - 对独占监视器所覆盖的 PA 执行按 VA 的指令缓存无效化指令。

  - 对独占监视器所覆盖的 PA 执行 TLB 维护。

- 实现可以受益于在单个执行线程中使 `LoadExcl` 和 `StoreExcl` 操作紧密相邻。这最小化了独占监视器状态在 `LoadExcl` 指令与 `StoreExcl` 指令之间被清除的可能性。因此，为获得最佳性能，Arm 强烈建议将单个执行线程中 `LoadExcl` 与 `StoreExcl` 指令之间的距离限制为 128 字节。

- 架构对可被标记为独占的独占保留粒度设置了 2048 字节的上限。出于性能原因，Arm 建议将被独占访问所访问的对象按独占保留粒度的大小相互间隔。这是性能指南而非功能要求。

- 在接受数据中止（Data Abort）异常之后，独占监视器的状态为 <span class="small">UNKNOWN</span>。

- 对于由 `LoadExcl`/`StoreExcl` 对访问的内存位置，如果 `StoreExcl` 指令的内存属性与同一执行线程中前一条 `LoadExcl` 指令的内存属性不同，行为是 <span class="small">CONSTRAINED UNPREDICTABLE</span> 的。当这种情况由于所访问地址的转换在 `LoadExcl` 指令与 `StoreExcl` 指令之间发生改变而发生时，<span class="small">CONSTRAINED UNPREDICTABLE</span> 行为如下：

  - `StoreExcl` 可能通过也可能失败，且 `StoreExcl` 返回的状态值为 <span class="small">UNKNOWN</span>。

    > #### Note
    >
    > 这意味着 `StoreExcl` 对某些内存属性改变的 `LoadExcl`/`StoreExcl` 对实例可能通过，而对其他内存属性改变的 `LoadExcl`/`StoreExcl` 对实例可能失败。

  - `StoreExcl` 所访问地址处的数据为 <span class="small">UNKNOWN</span>。

  > #### Note
  >
  > 本列表中的另一个要点涵盖了 `LoadExcl`/`StoreExcl` 对因使用指向同一 PA 的、具有不同属性的不同 VA 而导致内存属性不同的情况。

- 数据或统一缓存无效化、清理或清理并无效化指令对处于独占访问状态的本地或全局独占监视器的影响是 <span class="small">CONSTRAINED UNPREDICTABLE</span> 的，该指令可能清除监视器，也可能使其保持在独占访问状态。对于基于地址的维护指令，这同样适用于与执行该缓存维护指令的 PE 处于同一可共享域（由被维护地址的可共享域确定）中的其他 PE 的监视器。

  > #### Note
  >
  > Arm 强烈建议实现确保处于一个安全状态中的一个 PE 使用此类维护指令，不会导致对处于另一个安全状态中的 PE 的拒绝服务。

- 如果在 `LoadExcl` 指令与 `StoreExcl` 指令之间改变了 VA 到 PA 的映射，且该改变是使用 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance/-D8-17-2-Using-break-before-make-when-updating-translation-table-entries?lang=en#mdsec_using_break_before_make_when_updating_translation_table_entries" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance/-D8-17-2-Using-break-before-make-when-updating-translation-table-entries?lang=en#mdsec_using_break_before_make_when_updating_translation_table_entries">更新转换表项时使用 break-before-make</a>中所述的 break-before-make（先断后立）序列执行的，如果 `StoreExcl` 在对与 `StoreExcl` 相同 PA 的另一次写入之后执行，且该另一次写入是在旧转换被正确无效化且该无效化被正确同步之后执行的，则 `StoreExcl` 将不会通过其监视器检查。

  > #### Note
  >
  > Arm 预期在许多实现中，以下二者之一成立：
  >
  > - TLB 无效化将清除本地监视器或全局监视器之一。
  >
  > - PA 将在 `LoadExcl` 与 `StoreExcl` 之间被检查。

- PE 所访问地址的独占访问状态可能因另一个 PE 对同一 PA 执行 `PRFM PST*` 或 `RPRFM` 指令而丢失。这意味着对某个内存位置以非常高的速率重复 `PRFM PST*` 或 `RPRFM` 访问，可能阻碍另一个 PE 的前向进展。

- 如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2">FEAT_MTE2</a>，且如果一条 Tag Unchecked 的独占存储指令本不会执行存储并返回状态值 1，则以下情形是 <span class="small">CONSTRAINED UNPREDICTABLE</span> 的：

  - 该指令是一次 Tag Checked 访问，

  - 该指令是一次 Tag Unchecked 访问。

  更多信息，参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D10-The-Memory-Tagging-Extension?lang=en#cacjaehe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D10-The-Memory-Tagging-Extension?lang=en#cacjaehe">内存标记扩展</a>。

<!-- -->

<!-- -->

<!-- -->

> #### Note
>
> 在来自多个 PE 的反复竞争的 `LoadExcl`/`StoreExcl` 指令序列的情况下，实现必须确保至少一个 PE 取得前向进展。

###### B2.12.5.1 <span class="small">CONSTRAINED UNPREDICTABLE</span> 当 Load-Exclusive/Store-Exclusive 访问不同数量的寄存器时的行为

如本节所述，实现可以要求 Load-Exclusive/Store-Exclusive 对的指令访问相同数量的寄存器。在此类实现中，这意味着如果在单个执行线程中出现以下任一情形，行为是 <span class="small">CONSTRAINED UNPREDICTABLE</span> 的：

- 一条加载两个 32 位数量的 `LDXP` 指令之后，跟着一条对同一地址的、单个 64 位数量的 `STXR` 指令。

- 一条加载单个 64 位数量的 `LDXR` 指令之后，跟着一条对同一地址的、两个 32 位数量的 `STXP` 指令。

在这些情形下，<span class="small">CONSTRAINED UNPREDICTABLE</span> 行为必须是以下之一：

- `STXP` 或 `STXR` 指令产生一个外部数据中止。

- `STXP` 或 `STXR` 指令产生一个 <span class="small">IMPLEMENTATION DEFINED</span> <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU 故障</a>，使用 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a>.DFSC = `0b110101` 的数据中止故障状态码报告。

- `STXP` 或 `STXR` 指令总是失败，返回状态 1。

- `STXP` 或 `STXR` 指令总是通过，返回状态 0。

- 该 `STXP` 或 `STXR` 指令具有与其假设使用了与前一条 `LDXR` 或 `LDXP` 指令相同的大小和寄存器数量时相同的通过或失败行为。

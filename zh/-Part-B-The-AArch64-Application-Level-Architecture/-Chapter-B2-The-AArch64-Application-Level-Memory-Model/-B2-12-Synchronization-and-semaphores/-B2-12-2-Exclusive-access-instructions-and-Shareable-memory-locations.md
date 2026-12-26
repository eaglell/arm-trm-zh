##### ​B2.12.2 独占访问指令与 Shareable 内存位置

##### B2.12.2 独占访问指令与 Shareable 内存位置

在本节的上下文中，可共享内存位置是具有、或被视为具有 Inner Shareable 或 Outer Shareable 可共享性属性的内存位置。

对于可共享内存位置，独占访问指令依赖于：

- 系统中每个 PE 的一个*本地监视器（local monitor）*，它标记该 PE 执行 Load-Exclusive 的任何地址。本地监视器的操作如 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-1-Exclusive-access-instructions-and-Non-shareable-memory-locations?lang=en#chdhgdhh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-1-Exclusive-access-instructions-and-Non-shareable-memory-locations?lang=en#chdhgdhh">独占访问指令与 Non-shareable 内存位置</a>所述，不同之处在于：对于可共享内存，如果某条 Store-Exclusive 在该节中被描述为做以下至少之一，则它随后要受全局监视器的检查：

  - 更新内存。

  - 返回状态值 0。

  本地监视器可以忽略系统中其他 PE 的访问。

- 一个*全局监视器（global monitor）*，它为特定 PE 将某个 PA 标记为独占访问。此标记随后用于确定未被本地监视器判定失败的、对该地址的 Store-Exclusive 是否可以发生。由内存位置可共享域中的任何其他观察者对被标记块的成功写入，保证清除该标记。对于系统中的每个 PE，全局监视器：

  - 可以持有至少一个被标记的块。

  - 为它可以持有的每个被标记块维护一个状态机。

  > #### Note
  >
  > 对于每个 PE，架构仅要求全局监视器支持单个被标记地址。任何可能得益于在单个 PE 上使用多个被标记地址的情形都是 <span class="small">UNPREDICTABLE</span> 或 <span class="small">CONSTRAINED UNPREDICTABLE</span> 的，参见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-5-Load-Exclusive-and-Store-Exclusive-instruction-usage-restrictions?lang=en#chdhffei" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-5-Load-Exclusive-and-Store-Exclusive-instruction-usage-restrictions?lang=en#chdhffei">Load-Exclusive 与 Store-Exclusive 指令使用限制</a>。

> #### Note
>
> 全局监视器既可以驻留在 PE 内部，也可以作为位于内存接口处的次级监视器存在。监视器的 <span class="small">IMPLEMENTATION DEFINED</span> 方面意味着全局监视器和本地监视器可以合并为单个单元，前提是该单元执行本手册中定义的全局监视器和本地监视器功能。

对于可共享内存位置，在某些实现中且对某些内存类型而言，全局监视器的属性需要 PE 之外的功能。某些系统实现可能不会对内存的所有位置实现该功能。特别是，这可能适用于：

- 系统实现中不支持硬件缓存一致性的任何类型的内存。

- 在确实支持硬件缓存一致性的实现中的 Non-cacheable 内存或被视为 Non-cacheable 的内存。

在此类系统中，由系统定义：

- 是否实现全局监视器。

- 如果实现了全局监视器，它监视哪些地址范围或内存类型。

如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2">FEAT_MTE2</a>，对分配标签（Allocation Tag）的显式访问是否受全局监视器监视是 <span class="small">IMPLEMENTATION DEFINED</span> 的。更多信息参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D10-The-Memory-Tagging-Extension?lang=en#cacjaehe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D10-The-Memory-Tagging-Extension?lang=en#cacjaehe">内存标记扩展</a>。

> #### Note
>
> 为了在地址转换被禁用时支持使用 Load-Exclusive/Store-Exclusive 机制，系统可以在系统内存映射中定义至少一个内存位置（大小至少为转换粒度），以支持同一公共内部可共享域中所有 Arm PE 的全局监视器。然而，这不是架构要求。因此，需要互斥（mutual exclusion）的架构兼容软件不得依赖使用 Load-Exclusive/Store-Exclusive 机制，而必须使用诸如 Lamport Bakery 算法之类的软件算法来实现互斥。

由于实现可以选择将哪些内存类型视为 Non-cacheable，架构上保证实现全局独占监视器的唯一内存类型是：

- Inner Shareable、Inner Write-Back、Outer Write-Back 的 Normal 内存。

- Outer Shareable、Inner Write-Back、Outer Write-Back 的 Normal 内存。

架构仅要求以这种方式映射的<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babifjhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babifjhi">常规内存（Conventional memory）</a>支持该功能。

如果对于某个地址范围或内存类型未实现全局监视器，则对此类位置执行 Load-Exclusive 或 Store-Exclusive 指令具有以下一个或多个效应：

- 该指令产生一个外部中止（External abort）。

- 该指令产生一个 <span class="small">IMPLEMENTATION DEFINED</span> <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU 故障</a>。它使用 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a>.DFSC = `110101` 的数据中止故障状态码报告。

  如果为 EL1&0 转换机制产生了该 <span class="small">IMPLEMENTATION DEFINED</span> <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU 故障</a>，则：

  - 如果故障是由于第一阶段转换中定义的内存类型而产生，或第二阶段转换被禁用，则这是第一阶段故障，异常被取到 EL1。

  - 否则，该故障是第二阶段故障，异常被取到 EL2。

  该故障的优先级是 <span class="small">IMPLEMENTATION DEFINED</span> 的。

- 该指令被视为 `NOP`。

- 该 Load-Exclusive 指令被视为如同访问 Non-shareable 位置，但本地监视器的状态变为 <span class="small">UNKNOWN</span>。

- 该 Store-Exclusive 指令被视为如同访问 Non-shareable 位置，但本地监视器的状态变为 <span class="small">UNKNOWN</span>。在这种情况下，如果该独占存储指令是存储两个 64 位数量的独占存储对（store exclusive pair），则被存储的两个数量可能不会原子地存储。

- Store-Exclusive 指令的结果寄存器中保存的值变为 <span class="small">UNKNOWN</span>。

此外，对于由未实现独占访问或其他原子访问机制的非 PE 观察者产生的写事务，这些写入对 Arm PE 所使用的全局监视器和本地监视器的影响是 <span class="small">IMPLEMENTATION DEFINED</span> 的。这些写入可能不会清除其他 PE 的全局监视器，对于：

- 某些地址范围。

- 某些内存类型。

###### B2.12.2.1 全局独占监视器的操作

一条来自可共享内存的 Load-Exclusive 指令执行一次从内存的加载，并使该访问的 PA 被标记为请求 PE 的独占访问。该访问还可以使请求 PE 之前标记的任何其他 PA 的独占访问标记被移除。

> #### Note
>
> 全局监视器对每个 PE 仅支持单个未完成的到可共享内存的独占访问。

一个 PE 的 Load-Exclusive 指令对任何其他 PE 的全局监视器状态没有影响。

Store-Exclusive 指令执行一次到内存的条件存储：

- 仅当被访问的 PA 被标记为请求 PE 的独占访问，且请求 PE 的本地监视器和全局监视器状态机都处于独占访问状态时，存储才保证成功。在这种情况下：

  - 状态值 0 被返回到某个寄存器，以确认存储成功。

  - 请求 PE 的全局监视器状态机的最终状态是 <span class="small">IMPLEMENTATION DEFINED</span> 的。

  - 如果被访问的地址在任何其他 PE 的全局监视器状态机中被标记为独占访问，则该状态机转换到开放访问状态。

- 如果没有地址被标记为请求 PE 的独占访问，则存储不成功：

  - 状态值 1 被返回到某个寄存器，以指示存储失败。

  - 全局监视器不受影响，并对请求 PE 保持在开放访问状态。

- 如果一个不同的 PA 被标记为请求 PE 的独占访问，则存储是否成功是 <span class="small">IMPLEMENTATION DEFINED</span> 的：

  - 如果存储成功，状态值 0 被返回到某个寄存器，否则返回值 1。

  - 如果该 PE 的全局监视器状态机在 Store-Exclusive 指令之前处于独占访问状态，则该状态机是否转换到开放访问状态是 <span class="small">IMPLEMENTATION DEFINED</span> 的。

Store-Exclusive 指令定义了状态值返回到哪个寄存器。

在共享内存系统中，全局监视器为系统中的每个 PE 实现一个独立的状态机。用于 PE(n) 对可共享内存访问的状态机可以响应它可见的所有可共享内存访问。这意味着它响应：

- 由 PE(n) 产生的访问。

- 由内存位置可共享域中的其他观察者产生的访问。这些访问被标识为 (!n)。

在共享内存系统中，全局监视器为系统中每个能产生 Load-Exclusive 或 Store-Exclusive 指令的观察者实现一个独立的状态机。

全局监视器：

- 处于独占访问状态时是*置位（set）*的。

- 处于开放访问状态时是*清除（clear）*的。

**B2.12.2.1.1 清除全局监视器事件**

每当某个 PE 的全局监视器状态从独占访问变为开放访问时，就会产生一个事件并保存在该 PE 的事件寄存器（Event register）中。该寄存器由等待事件（Wait for Event）机制使用，参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state?lang=en#beicbjid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state?lang=en#beicbjid">进入低功耗状态的机制</a>。

<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-2-Exclusive-access-instructions-and-Shareable-memory-locations?lang=en#fig_chdihffj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-2-Exclusive-access-instructions-and-Shareable-memory-locations?lang=en#fig_chdihffj">图 B2-5</a> 展示了全局监视器中 PE(n) 的状态机。

<div id="fig_chdihffj" class="documents-fignone">

<div>

<span class="documents-figcap">图 B2-5 多处理器系统中全局监视器中 PE(n) 的状态机图</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e7f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e7f" alt="Global monitor state machine diagram for PE(n) in a multiprocessor system" />

</div>

关于标记的更多信息，参见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-3-Marking-and-the-size-of-the-marked-memory-block?lang=en#chddhajh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-3-Marking-and-the-size-of-the-marked-memory-block?lang=en#chddhajh">标记与被标记内存块的大小</a>。

> #### Note
>
> 对于全局监视器状态机（如 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-2-Exclusive-access-instructions-and-Shareable-memory-locations?lang=en#fig_chdihffj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-2-Exclusive-access-instructions-and-Shareable-memory-locations?lang=en#fig_chdihffj">图 B2-5</a> 所示）：
>
> - 架构不要求另一个 PE 的非 Load-Exclusive 加载指令对全局监视器有任何影响。
>
> - Store-Exclusive 指令是否成功更新内存，取决于被访问的地址是否与发出该 Store-Exclusive 指令的 PE 的被标记可共享内存地址匹配，以及本地监视器和全局监视器是否处于独占状态。因此，<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-2-Exclusive-access-instructions-and-Shareable-memory-locations?lang=en#fig_chdihffj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-2-Exclusive-access-instructions-and-Shareable-memory-locations?lang=en#fig_chdihffj">图 B2-5</a> 仅展示 (!n) 的操作如何引起 PE(n) 状态机的状态转换。
>
> - Load-Exclusive 指令只能更新发出该 Load-Exclusive 指令的 PE 的被标记可共享内存地址。
>
> - 当全局监视器处于独占访问状态时，`CLREX` 指令是否导致全局监视器从独占访问状态转换到开放访问状态是 <span class="small">IMPLEMENTATION DEFINED</span> 的。
>
> - 以下是 <span class="small">IMPLEMENTATION DEFINED</span> 的：
>
>   - 对 Non-shareable 内存位置的修改能否导致全局监视器从独占访问状态转换到开放访问状态。
>
>   - 对 Non-shareable 内存位置的 Load-Exclusive 指令能否导致全局监视器从开放访问状态转换到独占访问状态。

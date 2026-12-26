##### ​B2.4.2 完成与端点顺序

##### B2.4.2 完成与端点顺序

对于所有内存类型，完成规则定义如下：

- 对于某个可共享域（shareability domain），当以下所有条件均为真时，指向某个<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location">位置</a>（Location）的内存读取效应（Memory Read Effect）E<sub>1</sub> 即告完成：

  - 该可共享域内的观察者对同一<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location">位置</a>的任何内存写入效应都将一致性后于（Coherence-after）E<sub>1</sub>。

  - 与 E<sub>1</sub> 相关联的所有隐式 TTD 内存读取效应对该可共享域而言均已完成。

- 对于某个可共享域，当以下所有条件均为真时，指向某个<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location">位置</a>的内存写入效应（Memory Write Effect）E<sub>1</sub> 即告完成：

  - 该可共享域内的观察者对同一<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location">位置</a>的任何内存写入效应都将一致性后于 E<sub>1</sub>。

  - 该可共享域内的观察者对同一<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location">位置</a>的任何内存读取效应都将满足：要么<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#chdfbjic" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#chdfbjic">读取自内存</a>（Reads-from-memory）E<sub>1</sub>，要么<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#chdfbjic" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#chdfbjic">读取自内存</a>某个一致性后于 E<sub>1</sub> 的内存写入效应。

  - 与 E<sub>1</sub> 相关联的所有隐式 TTD 内存读取效应对该可共享域而言均已完成。

- 当与隐式 TTD 内存读取效应相关联的内存访问（包括隐式 TTD 内存写入效应）对该可共享域而言均已完成，且 TLB 已被更新时，该隐式 TTD 内存读取效应即对该可共享域完成。

此外，对于 Device-nGnRnE 内存，指向具有副作用的<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-2-Completion-and-endpoint-ordering?lang=en#beigdgdd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-2-Completion-and-endpoint-ordering?lang=en#beigdgdd">内存映射外设</a>（Memory-mapped peripheral）中某个<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_location">位置</a>的内存读取效应或内存写入效应，仅当该读取或写入同时满足以下两点时才算完成：

- 能够开始影响该<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-2-Completion-and-endpoint-ordering?lang=en#beigdgdd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-2-Completion-and-endpoint-ordering?lang=en#beigdgdd">内存映射外设</a>的状态。

- 能够触发所有相关联的副作用，无论这些副作用影响的是其他外围设备、PE 还是内存。

由指令 I<sub>1</sub> 生成的 DC 效应（DC Effect）或 IC 效应（IC Effect）在满足以下条件时即对该可共享域完成：

- 由 I<sub>1</sub> 生成的所有隐式 TTD 内存效应对该可共享域而言均已完成。

- 所有在作用范围内的缓存行均已按 I<sub>1</sub> 的要求被清理（clean）、失效（invalidate）或既清理又失效。

TLBI 效应（TLBI Effect）在满足以下条件时即对该可共享域完成：

- 由指定可共享域中的任何 PE 生成的所有在作用范围内的内存效应对该可共享域而言均已完成。

- 指定可共享域中任何 PE 的所有在作用范围内的 TLB 表项均已被失效。

任何缓存维护指令或 TLB 维护指令的完成，都包括其在所有同时受该指令以及为保证该维护指令可见性所必需的 `DSB` 操作影响的 PE 上的完成。

系统中各观察者之间的交互并不局限于通过一致性内存中的共享变量进行通信。例如，一个观察者可以配置中断控制器，使其向另一个观察者发起中断，以此作为一种消息传递形式。这些交互通常涉及一个额外的代理（agent），由其定义在不同观察者之间建立通信链路所需的指令序列。当这些形式的交互与共享变量结合使用时，可以使用 `DSB` 指令来强制它们之间的顺序。

> #### Note
>
> 对 Device-nGnRnE 内存的这一要求与内存访问已到达外设端点相一致。

> #### Note
>
> 这些完成规则意味着，例如，一条按 VA 操作、作用于 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-8-About-cache-maintenance-in-AArch64-state?lang=en#beihjcej" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-8-About-cache-maintenance-in-AArch64-state?lang=en#beihjcej">PoC</a> 的缓存维护指令，只有在 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-8-About-cache-maintenance-in-AArch64-state?lang=en#beihjcej" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-8-About-cache-maintenance-in-AArch64-state?lang=en#beihjcej">PoC</a> 处的内存已被更新之后才算完成。

###### B2.4.2.1 外围设备

本节定义内存映射外设，以及对某个外设的读取和写入的全序，该全序定义为<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-2-Completion-and-endpoint-ordering?lang=en#beibeejj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-2-Completion-and-endpoint-ordering?lang=en#beibeejj">外设到达顺序</a>（Peripheral arrival order）：

<span id="beigdgdd">内存映射外设（Memory-mapped peripheral）</span>  
*内存映射外设*占用一段大小为 <span class="small">IMPLEMENTATION DEFINED</span> 的内存区域，并且可以使用加载和存储指令进行访问。指向内存映射外设的<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_memory_effect" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_memory_effect">内存效应</a>（Memory effect）可能具有副作用，例如使该外设执行某个动作。从内存映射外设内的地址读取的值，可能不对应于最后写入这些地址的数据值。因此，指向内存映射外设的<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_memory_effect" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_memory_effect">内存效应</a>可能不出现在<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#chdfbjic" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#chdfbjic">读取自</a>（Reads-from）或<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#chdihcfb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#chdihcfb">一致性顺序</a>（Coherence order）关系中。

<!-- -->

<span id="beibeejj">外设到达顺序（Peripheral arrival order）</span>  
<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-2-Completion-and-endpoint-ordering?lang=en#beigdgdd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-2-Completion-and-endpoint-ordering?lang=en#beigdgdd">内存映射外设</a>的*外设到达顺序*是指向该外设的所有内存读取效应和内存写入效应上的一个全序。

若 E<sub>1</sub> 和 E<sub>2</sub> 指向同一外设，且以下任一条件成立，则<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_memory_effect" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_memory_effect">内存效应</a> E<sub>1</sub> 在该外设的外设到达顺序中被插入到<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_memory_effect" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_memory_effect">内存效应</a> E<sub>2</sub> 之前：

- 以下所有条件均成立：

  - E<sub>1</sub> 指向具有非重排序（non-Reordering）属性的 Device 内存。

  - E<sub>2</sub> 指向具有非重排序属性的 Device 内存。

  - 以下任一条件成立：

    - 未实现 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs">FEAT_XS</a>。

    - 以下所有条件均成立：

      - 实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs">FEAT_XS</a>。

      - E<sub>1</sub> 具有 XS 属性。

      - E<sub>2</sub> 具有 XS 属性。

    - 以下所有条件均成立：

      - 实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs">FEAT_XS</a>。

      - E<sub>1</sub> 不具有 XS 属性。

      - E<sub>2</sub> 不具有 XS 属性。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

- 以下所有条件均成立：

  - E<sub>1</sub> 指向具有非聚集（non-Gathering）属性的 Device 内存。

  - E<sub>2</sub> 指向具有非聚集属性的 Device 内存。

  - E<sub>1</sub> 有序先于（Ordered-before）E<sub>2</sub>。

- 以下所有条件均成立：

  - 以下任一条件成立：

    - E<sub>1</sub> 指向 Device 内存。

    - E<sub>1</sub> 指向不可缓存的 Normal 内存。

  - 以下任一条件成立：

    - E<sub>2</sub> 指向 Device 内存。

    - E<sub>2</sub> 指向不可缓存的 Normal 内存。

  - E<sub>1</sub> 屏障有序先于（Barrier-ordered-before）E<sub>2</sub>。

否则，以下恰好之一成立：

- E<sub>1</sub> 和 E<sub>2</sub> 被聚集为单个事务，并在该外设的外设到达顺序中呈现为一个效应。

- E<sub>1</sub> 在该外设的外设到达顺序中被插入到 E<sub>2</sub> 之前。

- E<sub>2</sub> 在该外设的外设到达顺序中被插入到 E<sub>1</sub> 之前。

在满足必要条件时，允许进行聚集（Gathering），但这不是必需的。

有关聚集要求的更多信息，请参见<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-1-Gathering-between-Memory-Effects?lang=en#sec_gathering_between_memory_effects" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-1-Gathering-between-Memory-Effects?lang=en#sec_gathering_between_memory_effects">内存效应之间的聚集</a>。

> #### Note
>
> 当实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs">FEAT_XS</a> 时，若 E<sub>1</sub> 和 E<sub>2</sub> 指向 Device-nGnRE 内存或 Device-nGnRnE 内存，且 E<sub>1</sub> 和 E<sub>2</sub> 位于同一内存映射外设之内，但 E<sub>1</sub> 和 E<sub>2</sub> 使用不同的 XS 属性，则其到达端点的顺序不由架构定义。

<!-- -->

带外有序先于（Out-of-band-ordered-before）  
当且仅当以下所有条件均成立时，效应 E<sub>1</sub> *带外有序先于*效应 E<sub>2</sub>：

- E<sub>1</sub> 是内存效应。

- 以下任一条件成立：

  - E<sub>1</sub> DSB 有序先于（DSB-ordered-before）E<sub>3</sub>。

  - E<sub>1</sub> 指令取指屏障有序先于（Instruction-fetch-barrier-ordered-before）E<sub>3</sub>。

- 存在一段以 E<sub>3</sub> 开头并间接导致生成 E<sub>2</sub> 的 <span class="small">IMPLEMENTATION DEFINED</span> 指令序列。

- E<sub>2</sub> 是内存效应。

若效应 E<sub>1</sub> 带外有序先于效应 E<sub>2</sub>，则 E<sub>1</sub> 有序先于 E<sub>2</sub>。

> #### Note
>
> Arm 预期，在大多数采用提前确认（early acknowledgment）的系统中，这些确认将来自建立全局可见性的点或其之后的点。在此类系统中作此预期，是为了使这些确认能够被用作实现 Arm 内存模型排序要求的机制的一部分。

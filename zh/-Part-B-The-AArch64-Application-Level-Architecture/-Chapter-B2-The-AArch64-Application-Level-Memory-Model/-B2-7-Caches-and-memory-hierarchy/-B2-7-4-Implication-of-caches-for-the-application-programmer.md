##### ​B2.7.4 缓存对应用程序员的
影响

##### B2.7.4 缓存对应用程序员的影响

在正常运行时，缓存对应用程序员基本上是不可见的。然而，当缓存的一致性（coherency）出现问题时，缓存就可能变得可见。这种一致性问题可能发生在以下情况：

- 系统中的其他代理（agent）更新内存位置，而这些代理不使用硬件一致性管理。

- 应用软件所作的内存更新必须在不使用硬件一致性管理的情况下，对系统中的其他代理可见。

例如：

- 在 DMA 访问缺乏硬件一致性管理的系统中，如果 DMA 控制器读取由某个 PE 的数据缓存所保存的内存位置，那么当该 PE 已在数据缓存中写入新数据、而 DMA 控制器读取的是内存中保存的旧数据时，就会发生一致性问题。

- 在哈佛结构（Harvard）缓存实现中，指令缓存与数据缓存是分离的，当新的指令数据已写入数据缓存、而指令缓存中仍然保存着旧的指令数据时，就会发生一致性问题。

###### B2.7.4.1 数据一致性问题

软件可以通过以下方式确保缓存的数据一致性：

- 在可能出现一致性问题的场合不使用缓存。这可以通过以下方式实现：

  - 使用 Non-cacheable 或 Write-Through 内存。

  - 不启用系统中的缓存。

- 使用缓存维护指令在软件中管理一致性问题。参见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-7-Caches-and-memory-hierarchy/-B2-7-3-Application-level-access-to-functionality-related-to-caches?lang=en#chdgbcai" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-7-Caches-and-memory-hierarchy/-B2-7-3-Application-level-access-to-functionality-related-to-caches?lang=en#chdgbcai">缓存相关功能的应用级访问</a>。

- 使用硬件一致性机制，确保不同可共享域（shareability domain）内的观察者对可缓存位置进行的内存数据访问的一致性，参见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-1-Normal-memory?lang=en#chdbfefd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-1-Normal-memory?lang=en#chdbfefd">非可共享的 Normal 内存</a>和<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-1-Normal-memory?lang=en#chdgaijg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-1-Normal-memory?lang=en#chdgaijg">可共享、内部可共享及外部可共享的 Normal 内存</a>。

  > #### 注
  >
  > 这些硬件一致性机制的性能是高度 <span class="small">IMPLEMENTATION SPECIFIC</span>（依实现而定）的。在某些实现中，该机制会抑制对可共享位置进行缓存的能力。在另一些实现中，缓存一致性硬件可以在管理可共享域内各观察者之间一致性的同时，将数据保存在缓存中。

> #### 注
>
> 并非所有这些机制都可直接供运行于 EL0 的软件使用，其中一些可能需要与运行于更高异常级别（Exception level）的软件进行交互。

###### B2.7.4.2 数据访问与指令访问之间的同步及一致性问题

在当前执行点之前多少条指令处进行取指是 <span class="small">IMPLEMENTATION DEFINED</span> 的。这种预取可以是固定数量或动态变化数量的指令，并且可以沿任何或所有可能的未来执行路径进行。对于所有类型的内存：

- 自该 PE 上最近一次<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg">上下文同步事件</a>以来，PE 可能已经在任意时刻从内存中取出了这些指令。

- 以这种方式取出的任何指令，如果程序执行有此需要，都可以在不从内存重新取出的情况下执行多次。在不存在 `a` <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg">上下文同步事件</a>的情况下，此类指令在不从内存重新取出的情况下可以执行的次数没有限制。

内存与取指之间一致性行为的相关信息可通过 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.{IDC, DIC} 位获知。当满足以下条件时，一次写入已与某个可共享域的取指实现一致：

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.{DIC, IDC} == {0, 0}  
被写入的位置已从数据缓存清理（clean）到<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babjcbhb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babjcbhb">统一点（Point of unification, PoU）</a>，且该清理已对该可共享域完成。随后该位置已从指令缓存失效（invalidate）到<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babjcbhb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babjcbhb">统一点（Point of unification, PoU）</a>，且该失效已对该可共享域完成。

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.{DIC, IDC} == {0, 1}  
该写入已对该可共享域完成。随后该位置已从指令缓存失效到<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babjcbhb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babjcbhb">统一点（Point of unification, PoU）</a>，且该失效已对该可共享域完成。

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.{DIC, IDC} == {1, 1}  
该写入已对该可共享域完成。

> #### 注
>
> 从微架构（microarchitectural）角度看，这意味着在一个实现中，以下两种情况不能同时成立：
>
> - 在从内存取指出现延迟之后，指令队列中的表项可能被乱序写入。
>
> - 对于一个实现：
>
>   - 当 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.DIC == 0 时，如果指令队列中存在未完成（outstanding）的表项，则指令队列中较后的表项不会受到来自其他核心的 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-43-IC-IVAU--Instruction-Cache-line-Invalidate-by-VA-to-PoU?lang=en#reg_aarch64_ic_ivau" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-43-IC-IVAU--Instruction-Cache-line-Invalidate-by-VA-to-PoU?lang=en#reg_aarch64_ic_ivau">IC IVAU</a> 指令的影响。
>
>   - 当 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.DIC == 1 时，如果指令队列中存在针对较早表项的未完成表项，而对队列中所保存位置发生了写入，则指令队列中的表项不会被失效。

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.{DIC, IDC} 的顺序影响的完整定义在<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh">由形式并发模型定义的顺序要求</a>中正式给出，本节的信息无意与该节相矛盾。

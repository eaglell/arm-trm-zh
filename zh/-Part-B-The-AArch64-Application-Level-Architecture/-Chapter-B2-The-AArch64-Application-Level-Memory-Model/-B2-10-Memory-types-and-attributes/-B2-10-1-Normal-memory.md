##### ​B2.10.1 Normal 内存

##### B2.10.1 Normal 内存

Normal 内存类型属性适用于系统中的大多数内存。它表明架构允许硬件对这些位置执行<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#chdjdihi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#chdjdihi">Speculative</a>（推测）数据读取访问，无论这些位置的访问权限如何。

Normal 内存类型具有以下属性：

- 对具有 Normal 属性的内存位置的显式内存写效应（Explicit Memory Write Effect）在有限时间内完成。

- 对于 Inner 和 Outer 可缓存性（Cacheability）均为 Non-cacheable 或 Write-Through 可缓存的 Normal 内存类型内存位置，对其的显式内存写效应必须在有限时间内到达该位置在内存系统中的端点（endpoint）。对同一位置的两次写（其中至少一次使用 Normal 内存类型）在到达端点之前可能被合并，除非两次写之间存在 ordered-before（先序于）关系。就本要求而言，<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babifjhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babifjhi">常规内存</a>（Conventional memory）中某一位置的端点是 PoC。

- 如果系统被配置为产生非对齐内存访问，则非对齐内存访问可以访问 Normal 内存。

- 不要求 PE 之外的内存系统能够识别多寄存器加载/存储指令所访问的元素。参见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-1-Normal-memory?lang=en#chdfgjcf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-1-Normal-memory?lang=en#chdfgjcf">访问 Normal 内存的多寄存器加载与存储</a>。

- 当加载或存储指令执行一系列内存访问（而非单拷贝原子性规则中定义的单次单拷贝原子访问）时，这些访问可能因执行该加载或存储指令而发生多次。

> #### 注
>
> 对所有内存类型，均禁止对其他观察者可见的写推测（write speculation）。

> #### 注
>
> - Normal 内存属性适用于幂等（idempotent）的内存位置，即满足以下所有性质的位置：
>
>   - 读访问可以重复而无副作用。
>
>   - 重复的读访问返回最后写入被读资源的值。
>
>   - 读访问可以取回额外的内存位置而无副作用。
>
>   - 如果被访问位置的内容在重复写之间保持不变，或如本节所述因异常而保持不变，则写访问可以重复而无副作用。
>
>   - 可以支持非对齐访问。
>
>   - 访问在到达目标内存系统之前可以被合并。
>
> - Normal 内存允许推测读取，并可能受中间缓冲和数据转发的影响。如果非幂等的内存位置被映射为 Normal 内存，可能发生以下情况：
>
>   - 内存访问返回 <span class="small">UNKNOWN</span>（未知）值。
>
>   - 对内存映射外设产生 <span class="small">UNPREDICTABLE</span> 的影响。
>
> - 如 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-2-Atomicity-in-the-Arm-architecture?lang=en#chdhfcde" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-2-Atomicity-in-the-Arm-architecture?lang=en#chdhfcde">Arm 架构中的原子性</a>所述，生成一系列访问的指令可能因在访问序列期间发生异常而被放弃。从异常返回时，该指令将重新执行，因此一个或多个内存位置可能被访问多次。这可能导致对在两次写访问之间已被改变的位置进行重复写访问。

以下各节描述 Normal 内存的其他属性：

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-1-Normal-memory?lang=en#chdbaeji" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-1-Normal-memory?lang=en#chdbaeji">可共享的 Normal 内存</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-1-Normal-memory?lang=en#chdbfefd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-1-Normal-memory?lang=en#chdbfefd">不可共享的 Normal 内存</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-1-Normal-memory?lang=en#chdjbaah" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-1-Normal-memory?lang=en#chdjbaah">Normal 内存的可缓存性属性</a>。

另见：

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-1-Normal-memory?lang=en#chdfgjcf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-1-Normal-memory?lang=en#chdfgjcf">访问 Normal 内存的多寄存器加载与存储</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-2-Atomicity-in-the-Arm-architecture?lang=en#chdhfcde" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-2-Atomicity-in-the-Arm-architecture?lang=en#chdhfcde">Arm 架构中的原子性</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers?lang=en#beigfafg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers?lang=en#beigfafg">内存屏障</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-2-Atomicity-in-the-Arm-architecture/-B2-2-5-Concurrent-modification-and-execution-of-instructions--CMODX-?lang=en#chdhajid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-2-Atomicity-in-the-Arm-architecture/-B2-2-5-Concurrent-modification-and-execution-of-instructions--CMODX-?lang=en#chdhajid">指令的并发修改与执行</a>。

###### B2.10.1.1 可共享的 Normal 内存

Normal 内存位置具有的可共享性（Shareability）属性为以下之一：

- Inner Shareable（内部可共享），表示它跨 Inner Shareable 可共享域生效。

- Outer Shareable（外部可共享），表示它跨 Inner Shareable 和 Outer Shareable 两个可共享域生效。

- Non-shareable（不可共享）。

可共享性属性定义了该位置的数据一致性（coherency）要求，硬件必须强制满足这些要求。它们不影响取指的一致性要求，参见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-7-Caches-and-memory-hierarchy/-B2-7-4-Implication-of-caches-for-the-application-programmer?lang=en#chdjdajf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-7-Caches-and-memory-hierarchy/-B2-7-4-Implication-of-caches-for-the-application-programmer?lang=en#chdjdajf">数据访问与指令访问之间的同步与一致性问题</a>。

> #### 注
>
> - 系统设计者可以使用可共享性属性来指定 Normal 内存中必须保持一致性的位置。但是，软件开发者不得假设将内存位置指定为 Non-shareable 就允许软件对该位置在共享内存系统中不同 PE 之间的不一致性做出假设。这类假设在使用可共享性属性的不同多处理实现之间不可移植。任何多处理实现都可能实现在不同处理单元之间天然共享的缓存。
>
> - 本架构假设所有使用同一操作系统或管理程序（hypervisor）的 PE 都位于同一 Inner Shareable 可共享域中。

**B2.10.1.1.1 Shareable、Inner Shareable 与 Outer Shareable 的 Normal 内存**

Arm 架构将系统抽象为一系列 Inner 和 Outer 可共享域。

每个 Inner Shareable 域包含一组观察者（observer），对于该组中任一成员使用 Inner Shareable 属性进行的数据访问，该组中的每个成员都是数据一致的。

每个 Outer Shareable 域包含一组观察者，对于该组中任一成员使用 Outer Shareable 属性进行的数据访问，该组中的每个成员都是数据一致的。

以下性质同样成立：

- 每个观察者只是一个 Inner Shareable 域的成员。

- 每个观察者只是一个 Outer Shareable 域的成员。

- Inner Shareable 域中的所有观察者总是同一 Outer Shareable 域的成员。这意味着一个 Inner Shareable 域是某个 Outer Shareable 域的子集，尽管不要求是真子集。

> #### 注
>
> - 由于对 Non-cacheable 位置的所有数据访问对所有观察者都是数据一致的，Non-cacheable 位置总是被视为 Outer Shareable。
>
> - Inner Shareable 域预期是由单个管理程序或操作系统控制的 PE 集合。

可共享性属性使用的细节是系统特定的。<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-1-Normal-memory?lang=en#ex_chdgbdbh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-1-Normal-memory?lang=en#ex_chdgbdbh">示例 B2-1</a> 展示了它们可能的用法。

> <span class="documents-figcap"> 示例 B2-1 可共享性属性的使用 </span>
>
> <div>
>
> </div>
>
> 在一个示例实现中，某个包含两个 PE 集群（cluster）的子系统具有以下系统需求：
>
> - 在每个集群中，该集群内各 PE 的数据缓存或统一缓存对于所有对具有 Inner Shareable 属性的内存位置的数据访问都是透明的。
>
> - 但是，在两个集群之间，这些缓存：
>
>   - 对于仅具有 Inner Shareable 属性的数据访问，不要求保持一致。
>
>   - 对于具有 Outer Shareable 属性的数据访问，保持一致。
>
> 在该系统中，就 Inner Shareable 属性而言，每个集群位于不同的可共享域，因而运行独立的操作系统或管理程序；但就 Outer Shareable 属性而言，该子系统的所有组件都位于同一可共享域。
>
> 一个系统可以实现两个这样的子系统。如果一个子系统的数据缓存或统一缓存对来自另一个子系统的访问不是透明的，则该系统具有两个 Outer Shareable 可共享域。

具有两个层级的可共享性意味着系统设计者可以降低那些不需要属于 Outer Shareable 可共享域的共享内存位置的性能与功耗开销。

对于可共享的 Normal 内存，Load-Exclusive 和 Store-Exclusive 同步原语会考虑同一可共享域中多个观察者进行访问的可能性。

###### B2.10.1.2 不可共享的 Normal 内存

对于 Normal 内存位置，Non-shareable 属性标识很可能仅由单个 PE 访问的 Normal 内存。

具有 Non-shareable 属性的 Normal 内存位置不要求硬件使不同观察者的数据访问保持一致，除非该内存是 Non-cacheable 的。对于 Non-shareable 的位置，如果其他观察者共享内存系统，则在缓存的存在可能导致观察者之间通信出现一致性问题的情况下，软件必须使用缓存维护指令。这一缓存维护要求是对保证内存排序所需的屏障操作的补充。

对于 Non-shareable 的 Normal 内存，Load-Exclusive 和 Store-Exclusive 同步原语是否考虑多个观察者进行访问的可能性是 <span class="small">IMPLEMENTATION DEFINED</span> 的。

###### B2.10.1.3 Normal 内存的可缓存性属性

每个 Normal 内存区域被赋予的可缓存性属性为以下之一：

- Write-Back Cacheable（写回可缓存）。

- Write-Through（写穿透）。

- Non-cacheable（不可缓存）。

此外，对于 Write-Back Cacheable 和 Write-Through 的 Normal 内存区域：

- 区域可以被赋予针对读访问和写访问的缓存分配提示（cache allocation hint）。

- 缓存分配提示是否可以具有 Transient（瞬态）或 Non-transient（非瞬态）的附加属性是 <span class="small">IMPLEMENTATION DEFINED</span> 的。

更多信息另见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-3-Cacheability--cache-allocation-hints--and-cache-transient-hints?lang=en#chddcdie" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-3-Cacheability--cache-allocation-hints--and-cache-transient-hints?lang=en#chddcdie">可缓存性、缓存分配提示与缓存瞬态提示</a>。

一个内存位置可以被标记为具有不同的可缓存性属性，例如在 VA 到 PA 映射中使用别名（alias）时：

- 如果属性仅在缓存分配提示上不同，则这不影响对该位置访问的行为。

- 对于其他情况，另见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-11-Mismatched-memory-attributes?lang=en#chdghffd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-11-Mismatched-memory-attributes?lang=en#chdghffd">不匹配的内存属性</a>。

可缓存性属性提供了一种与位于某内存区域可共享域之外的观察者进行一致性控制的机制。在某些情况下，使用 Write-Through 或 Non-cacheable 的内存区域可能比使用硬件一致性机制或缓存维护例程提供更好的一致性控制机制。为此，架构对 Non-cacheable 或 Write-Through 内存要求以下性质：

- 对于某一层缓存而言为 Non-cacheable 或 Write-Through 的内存位置，由在该层缓存之内访问内存系统的观察者所完成的写，对于在该层缓存之外访问内存系统的所有观察者均可见，无需显式的缓存维护。

- 对于某一层缓存而言为 Non-cacheable 或 Write-Through 的内存位置，由在该层缓存之外访问内存系统的观察者所完成的写，对于在该层缓存之内访问内存系统的所有观察者均可见，无需显式的缓存维护。

- 对于访问 Non-cacheable 或 Write-Through 的 Normal 内存，`DMB` 指令在对单个外设或 <span class="small">IMPLEMENTATION DEFINED</span> 大小的内存块的所有访问上引入 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-7-Ordering-relations?lang=en#chdbfffg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-7-Ordering-relations?lang=en#chdbfffg">Barrier-ordered-before</a>（屏障先序于）关系。更多信息另见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-7-Ordering-relations?lang=en#beijgcdf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-7-Ordering-relations?lang=en#beijgcdf">排序关系</a>。

> #### 注
>
> 实现可以使用缓存分配提示来指示缓存可能带来的性能收益。例如，程序员可能知道某块内存不会再被访问，最好按 Non-cacheable 对待。仅在缓存分配提示上不同的属性之间所区分的内存区域，只是作为性能提示而存在。

对于 Normal 内存，Arm 架构提供了针对两个概念性缓存层级（即*内部*（inner）缓存和*外部*（outer）缓存）各自独立定义的可缓存性属性。这些概念性缓存层级与实际实现的物理缓存层级之间的关系是 <span class="small">IMPLEMENTATION DEFINED</span> 的，并且可以与 Inner 和 Outer 可共享域之间的边界不同。但是：

- Inner 指最内层的缓存，即最靠近 PE 的缓存，并且总是包括最低层级的缓存。

- 由 Inner 可缓存性属性控制的缓存不能位于由 Outer 可缓存性属性控制的缓存之外。

- 一个实现可以没有任何外部缓存。

<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-1-Normal-memory?lang=en#ex_chdbabge" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-1-Normal-memory?lang=en#ex_chdbabge">示例 B2-2</a>、<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-1-Normal-memory?lang=en#ex_chdchijc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-1-Normal-memory?lang=en#ex_chdchijc">示例 B2-3</a>和 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-1-Normal-memory?lang=en#ex_chdhaafa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-1-Normal-memory?lang=en#ex_chdhaafa">示例 B2-4</a>描述了实现具有三层缓存（*第 1 层*（L1）到*第 3 层*（L3））的系统的可能方式。

> #### 注
>
> - L1 缓存是最靠近 PE 的层级，参见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-7-Caches-and-memory-hierarchy/-B2-7-2-Memory-hierarchy?lang=en#chdfijci" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-7-Caches-and-memory-hierarchy/-B2-7-2-Memory-hierarchy?lang=en#chdfijci">内存层次结构</a>。
>
> - 在管理一致性时，系统设计必须同时考虑 Inner 和 Outer 可缓存性属性以及可共享性属性。这是因为硬件可能必须管理某一概念层级上缓存的一致性，即使另一个概念层级具有 Non-cacheable 属性。

> <span class="documents-figcap"> 示例 B2-2 具有两层内部缓存和一层外部缓存的实现 </span>
>
> <div>
>
> </div>
>
> 实现系统中的三层缓存 L1 到 L3，其中：
>
> - Inner 可缓存性属性应用于 L1 和 L2 缓存。
>
> - Outer 可缓存性属性应用于 L3 缓存。

> <span class="documents-figcap"> 示例 B2-3 具有三层内部缓存且无外部缓存的实现 </span>
>
> <div>
>
> </div>
>
> 实现系统中的三层缓存 L1 到 L3，并将 Inner 可缓存性属性应用于 L1、L2 和 L3 缓存。不使用 Outer 可缓存性属性。

> <span class="documents-figcap"> 示例 B2-4 具有一层内部缓存和两层外部缓存的实现 </span>
>
> <div>
>
> </div>
>
> 实现系统中的三层缓存 L1 到 L3，其中：
>
> - Inner 可缓存性属性应用于 L1 缓存。
>
> - Outer 可缓存性属性应用于 L2 和 L3 缓存。

###### B2.10.1.4 访问 Normal 内存的多寄存器加载与存储

对于从某一异常级别加载或存储多个通用寄存器的所有指令，不要求 PE 之外的内存系统能够识别这些加载或存储指令所访问元素的大小。

对于从某一异常级别加载或存储一个或多个 SVE 或 Advanced SIMD&FP 寄存器的所有指令，不要求 PE 之外的内存系统能够识别这些加载或存储指令所访问元素的大小。

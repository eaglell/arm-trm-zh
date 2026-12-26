##### ​B2.6.10 Load-Acquire、Load-AcquirePC 与
Store-Release

##### B2.6.10 Load-Acquire、Load-AcquirePC 与 Store-Release

Arm 提供了一组指令，其对加载具有 Acquire 语义，对存储具有 Release 语义。这些指令支持* Release Consistency sequentially consistent*（RCsc，顺序一致的释放一致性）模型。架构还为具有 AcquirePC 语义的 Load-AcquirePC 指令提供了可选支持。Load-AcquirePC 与 Store-Release 的组合可用来支持较弱的*Release Consistency processor consistent*（RCpc，处理器一致的释放一致性）模型。

Load-Acquire 和 Load-AcquirePC 指令的完整定义在 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh">形式并发模型定义的排序要求</a> 中有正式阐述。本节对 Load-Acquire 和 Load-AcquirePC 指令的介绍无意与该节相矛盾。

Load-Acquire 和 Load-AcquirePC 指令的基本原理都是在以下两者之间引入顺序：

- 由 Load-Acquire 或 Load-AcquirePC 指令产生的内存访问。

- 在程序顺序上位于 Load-Acquire 或 Load-AcquirePC 指令之后的内存访问，使得在每个 PE 被要求一致地观察（observe coherently）该访问的范围内，该 PE 先观察到由 Load-Acquire 或 Load-AcquirePC 指令产生的内存访问，然后才在该 PE 被要求一致地观察这些访问的范围内，观察到在程序顺序上位于 Load-Acquire 或 Load-AcquirePC 指令之后的任何内存访问。

使用 Load-Acquire 或 Load-AcquirePC 指令会在各指令的<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_memory_effect" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_memory_effect">内存效应</a>（Memory effect）之间建立顺序，如 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-7-Ordering-relations?lang=en#chdbfffg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-7-Ordering-relations?lang=en#chdbfffg">Barrier-ordered-before</a> 的定义中所述。

Store-Release 指令的完整定义在 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh">形式并发模型定义的排序要求</a> 中有正式阐述，本节对 Store-Release 指令的介绍无意与该节相矛盾。

Store-Release 指令的基本原理是在以下两者之间引入顺序：

- 一组内存访问 RWx，即执行该 Store-Release 指令的 PE 所产生的、在程序顺序上位于该 Store-Release 指令之前的内存访问，连同来自其他 PE 的、在该 PE 被要求一致地观察它们的范围内的那些内存访问，这些访问均在该 PE 执行 Store-Release 之前已被其观察到。

- 由 Store-Release 产生的内存访问（Wrel），使得在每个 PE 被要求一致地观察这些访问的范围内，所有内存访问 RWx 均被该 PE 观察到之后，Wrel 才在该 PE 被要求一致地观察该访问的范围内被该 PE 观察到。

使用 Store-Release 指令会在各指令的<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_memory_effect" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_memory_effect">内存效应</a>之间建立顺序，如 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-7-Ordering-relations?lang=en#chdbfffg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-7-Ordering-relations?lang=en#chdbfffg">Barrier-ordered-before</a> 的定义中所述。

当 Load-Acquire 在程序顺序上位于 Store-Release 之后时，在每个 PE 被要求一致地观察该访问的范围内，该 PE 先观察到由 Store-Release 指令产生的内存访问，然后才观察到由 Load-Acquire 指令产生的内存访问。当 Store-Release 指令在程序顺序上位于 Load-AcquirePC 指令之前时，此规则不适用。

此外，在对 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-2-Completion-and-endpoint-ordering?lang=en#beigdgdd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-2-Completion-and-endpoint-ordering?lang=en#beigdgdd">内存映射外设</a>的访问上使用 Load-Acquire、Load-AcquirePC 或 Store-Release 指令时，会在访问该外设的各指令的<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_memory_effect" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_memory_effect">内存效应</a>之间引入顺序，如 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-2-Completion-and-endpoint-ordering?lang=en#beibeejj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-4-Additional-ordering-requirements-outside-of-the-scope-of-the-formal-concurrency-model/-B2-4-2-Completion-and-endpoint-ordering?lang=en#beibeejj">外设到达顺序</a>（Peripheral arrival order）的定义中所述。

除 Load-Acquire Exclusive Pair 和 Store-Release-Exclusive Pair 之外，Load-Acquire、Load-AcquirePC 和 Store-Release 仅访问单个数据元素。

Load-Acquire Exclusive Pair 和 Store-Release Exclusive Pair 访问两个数据元素。

Store-Release Exclusive 指令仅在存储成功时才具有 release 语义。

> #### 注
>
> - 每个 Load-Acquire Exclusive 和 Store-Release Exclusive 指令本质上是等效的 Load-Exclusive 或 Store-Exclusive 指令的一个变体。所有使用限制和单副本原子性（single-copy atomicity）属性：
>
>   - 适用于 Load-Exclusive 指令的限制和属性同样适用于 Load-Acquire Exclusive 指令。
>
>   - 适用于 Store-Exclusive 指令的限制和属性同样适用于 Store-Release Exclusive 指令。
>
> - Load-Acquire、Load-AcquirePC 和 Store-Release 指令可以免除使用显式 `DMB` 指令的要求。

#### ​B2.3 形式并发模型定义的排序要求

#### B2.3 形式并发模型定义的排序要求

本节所述的内容与[形式并发模型](https://developer.arm.com/herd7)中描述的内容相对应。各种关系的定义（包括但不限于 Dependency-ordered-before、Barrier-ordered-before 或 Atomic-ordered-before）是从形式并发模型自动转写而来的。

Arm 内存模型引入了若干关系，如下所示：

- *内在关系（Intrinsic relations）*；例如，内在数据依赖（Intrinsic Data Dependencies）、内在控制依赖（Intrinsic Control Dependencies）、内在顺序依赖（Intrinsic Order Dependencies）以及转换内在先于（Translation-intrinsically-before）是源自指令语义的硬件要求。

- *后于关系（After relations）*；例如 Coherence-after 和 TLBI-after 是在特定执行中恰好按该方向定向的关系，但在不同的执行中可能按另一方向定向。

- *观察关系（Observation relations）*；例如 Explicit-Observed-by 和 TLBI-Observed-by 构建在*后于关系*之上，用于描述一次执行。

- *有序关系（Ordered relations）*；例如 Ordered-before 和 TLBI-ordered-before 是硬件在所有执行中都必须遵守的架构要求。

本节描述 Arm 内存模型中的观察与排序。它包含以下小节：

<div>

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#beiciieg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#beiciieg">基本定义</a>

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-2-Intrinsic-Dependency-relations?lang=en#chdejiaeh1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-2-Intrinsic-Dependency-relations?lang=en#chdejiaeh1">内在依赖关系</a>

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-3-Tag-check-intrinsically-before?lang=en#chdhhcaff3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-3-Tag-check-intrinsically-before?lang=en#chdhhcaff3">Tag-check-intrinsically-before</a>

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-4-Translation-intrinsically-before?lang=en#chdjieaea8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-4-Translation-intrinsically-before?lang=en#chdjieaea8">Translation-intrinsically-before</a>

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-5-Fetch-intrinsically-before?lang=en#chdfijdbf2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-5-Fetch-intrinsically-before?lang=en#chdfijdbf2">Fetch-intrinsically-before</a>

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-6-Dependency-relations?lang=en#chdecdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-6-Dependency-relations?lang=en#chdecdjc">依赖关系</a>

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-7-Ordering-relations?lang=en#beijgcdf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-7-Ordering-relations?lang=en#beijgcdf">排序关系</a>

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-8-Observation-relations?lang=en#chdgcgjbi0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-8-Observation-relations?lang=en#chdgcgjbi0">观察关系</a>

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-9-Definition-of-an-Architecturally-Allowed-Execution?lang=en#beigbaca" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-9-Definition-of-an-Architecturally-Allowed-Execution?lang=en#beigbaca">架构允许执行的定义</a>

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-10-Alternative-formulations-of-the-External-visibility-requirement-for-Explicit-Memory-Effects?lang=en#b23ecegc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-10-Alternative-formulations-of-the-External-visibility-requirement-for-Explicit-Memory-Effects?lang=en#b23ecegc">显式内存效应外部可见性要求的替代表述</a>

</div>

关于内存访问端点排序的更多信息，参见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-2-Device-memory?lang=en#chdibdaj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-2-Device-memory?lang=en#chdibdaj">重排序</a>。

在 Arm 内存模型中，可共享性（Shareability）内存属性指示硬件必须在一组观察者之间确保内存一致性的程度。参见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes?lang=en#chddaiha" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes?lang=en#chddaiha">内存类型与属性</a>。

Arm 架构还定义了额外的内存属性及相关行为，它们在本手册的系统级部分中定义。参见：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model?lang=en#beididbi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model?lang=en#beididbi">AArch64 系统级内存模型</a>。

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture?lang=en#caciiijc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture?lang=en#caciiijc">AArch64 虚拟内存系统架构</a>。

另见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-11-Mismatched-memory-attributes?lang=en#chdghffd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-11-Mismatched-memory-attributes?lang=en#chdghffd">不匹配的内存属性</a>。

本节所述的形式内存模型覆盖内存系统功能的很大一部分，但并非全部。特别是，以下内容在范围内：

- 对显式访问内存的指令（例如 `LDR`、`STR`、`SWP` 等）的排序要求。

  - 这包括任意两个显式内存效应（Explicit Memory Effects）之间的排序要求，其中：

    - 这些显式内存效应指向同一位置（Location），且来自相同或不同的 PE。

    - 一个或两个显式内存效应由原子指令产生。

    - 一条屏障指令在程序顺序上位于这些显式内存效应之间。

    - 这些显式内存效应之间存在依赖。

  - 并排除以下情形：

    - 至少一个显式内存效应由 SVE 指令产生。

    - 至少一个显式内存效应由 SME 指令产生。

    - 至少一个显式内存效应由 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_mops" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_mops">FEAT_MOPS</a> 添加的指令产生。

- 与<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture?lang=en#caciiijc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture?lang=en#caciiijc">虚拟内存系统架构</a>相关的排序要求：

  - 这包括：

    - 隐式 TTD 内存读取效应。

    - 当实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_haf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_haf">FEAT_HAF</a> 或 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_hafdbs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_hafdbs">FEAT_HAFDBS</a> 时的隐式 TTD 内存写入效应。

    - 引发数据中止（Data Abort）异常的 MMU 故障效应。

  - 这不包括：

    - 与地址转换指令相关的任何效应。

    - 与指令取指的地址转换相关的任何效应。

    - 属于不同转换级别或阶段的隐式 TTD 内存效应之间的排序要求。

    - 与 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_hdbss" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_hdbss">FEAT_HDBSS</a> 相关的排序要求。

    - 与 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_hacdbs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_hacdbs">FEAT_HACDBS</a> 相关的排序要求。

- 当实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2">FEAT_MTE2</a> 时，与标签检查（tag check）相关的排序要求。这包括：

  - 由标签检查（tag checked）指令产生的隐式标签内存读取效应。

  - 由标签加载、标签存储、标签与数据存储以及批量分配标签访问指令产生的显式标签内存效应。

  - 由标签检查指令产生的 TagCheck 故障效应。

- 与指令取指相关的排序要求。这包括：

  - 因指令取指而产生的隐式指令内存读取效应。

  - DC CVAU 效应。

  - IC 效应。

  - 未定义指令故障效应。

> #### Note
>
> Arm 正在对内存系统架构的许多特性进行形式化，但这项工作目前尚未完成。以下内容不在范围内：
>
> - 与<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state/-D1-7-1-Wait-for-Event?lang=en#mdsec__event_register" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state/-D1-7-1-Wait-for-Event?lang=en#mdsec__event_register">事件寄存器（Event Register）</a>相关的排序要求。
>
> - 与独占监视器（Exclusives monitor）相关的排序要求。
>
> - 内存访问的端点到达。
>
> - 内存访问与外设之间的交互。
>
> - 与异步异常及错误异常相关的排序要求。
>
> - 与通用中断控制器相关的排序要求。
>
> - 直接与间接系统寄存器读写的排序要求。
>
> - 与 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_gcs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_gcs">FEAT_GCS</a> 相关的排序要求。
>
> - 与 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_spe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_spe">FEAT_SPE</a> 相关的排序要求。
>
> - 与 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_trbe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_trbe">FEAT_TRBE</a> 相关的排序要求。
>
> - 与 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> 相关的排序要求。
>
> - 与 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture?lang=en#ras_pe_architecture" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture?lang=en#ras_pe_architecture">RAS PE 架构</a>相关的排序要求。
>
> - 由 `DC CVAU, Xt` 指令以外的 `DC` 指令产生的 DC 效应的排序要求。
>
> - 这些将在未来版本的 Arm 架构中逐步解决，但在那之前，所需行为在 Arm ARM 的正文和伪代码中以较不正式的方式描述。

就内存模型而言，因执行某条指令而产生的所有效应都被视为由执行该指令的 PE 产生。指令在 Arm 内存模型范围内的所有效应的清单进一步呈现于 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_effects" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_effects">效应</a>。

在本节<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh">形式并发模型定义的排序要求</a>中，假定以下所有条件：

- 以下之一成立：

  - 所有 PE 都属于同一内部可共享域（Inner Shareable domain），且所有内存效应都指向 Inner Shareable 或 Outer Shareable 内存，前提是没有 TLB 无效化操作或其对应的 `DSB` 指定 Non-shareable 域。

  - 所有 PE 都属于同一外部可共享域（Outer Shareable domain），且所有内存效应都指向 Outer Shareable 内存，前提是没有 TLB 无效化操作或其对应的 `DSB` 指定 Non-shareable 域或内部可共享域。

  - 所有 PE 都属于同一全系统域（Full System domain），且所有内存效应都指向 Normal、Inner Non-cacheable、Outer Non-cacheable 内存；或所有内存效应都指向 Normal、Inner Write-Through、Outer Write-Through 内存；或所有内存效应都指向 Device 内存，前提是所有屏障都指定全系统域且没有 TLB 无效化操作。

- 所有内存效应都指向 Normal、Inner Write-Back、Outer Write-Back 内存。只要产生内存效应的指令的行为对该内存类型是有保证的，<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh">形式并发模型定义的排序要求</a>中的行为同样适用于指向具有 Normal、Inner Write-Back、Outer Write-Back 以外属性的内存（例如 Device 或 Inner Write-Through、Outer Write-Through）的内存效应。例如，原子指令仅对 Normal、Inner Write-Back、Outer Write-Back、Shareable 内存保证是原子的。指向具有 Normal、Inner Write-Back、Outer Write-Back 以外属性的内存的内存效应，可能需要超出<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh">形式并发模型定义的排序要求</a>所规定的额外排序行为。此类额外行为在 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes?lang=en#chddaiha" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes?lang=en#chddaiha">内存类型与属性</a> 中描述。

- 指向给定位置的所有内存效应都没有使用 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-11-Mismatched-memory-attributes?lang=en#chdghffd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-11-Mismatched-memory-attributes?lang=en#chdghffd">不匹配的内存属性</a>中所述的不匹配内存属性。

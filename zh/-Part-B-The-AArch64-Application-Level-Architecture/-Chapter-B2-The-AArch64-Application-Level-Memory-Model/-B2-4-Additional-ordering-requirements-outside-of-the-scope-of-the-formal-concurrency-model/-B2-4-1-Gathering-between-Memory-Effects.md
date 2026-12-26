##### ​B2.4.1 内存效应之间的
聚集

##### B2.4.1 内存效应之间的聚集

聚集  
当以下任一条件成立时，即发生内存效应 E<sub>1</sub> 与内存效应 E<sub>2</sub> 之间的*聚集（Gathering）*：

- 以下全部条件成立：

  - E<sub>1</sub> 和 E<sub>2</sub> 属于同一类型，即均为内存读取效应（Memory Read Effect）或均为内存写入效应（Memory Write Effect）。

  - E<sub>1</sub> 和 E<sub>2</sub> 访问同一位置（Location）。

  - E<sub>1</sub> 和 E<sub>2</sub> 以如下方式到达外设（peripheral）或底层存储（underlying storage）：该外设观察到的事务数量少于程序简单顺序执行时本应产生的事务数量。

- 以下全部条件成立：

  - E<sub>1</sub> 和 E<sub>2</sub> 属于同一类型，即均为内存读取效应或均为内存写入效应。

  - E<sub>1</sub> 和 E<sub>2</sub> 访问不同的位置。

  - E<sub>1</sub> 和 E<sub>2</sub> 以如下方式到达外设或底层存储：该外设观察到的事务数量少于程序简单顺序执行时本应产生的事务数量。

- 以下全部条件成立：

  - E<sub>1</sub> 是一个内存写入效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - E<sub>1</sub> 和 E<sub>2</sub> 访问同一位置。

  - E<sub>2</sub> 的数据来自 E<sub>1</sub>，且这一传递发生在系统中位于外设或底层存储之前的某个点上。

  - E<sub>2</sub> 是一个内存读取效应。

> #### Note
>
> - 这同样适用于来自缓存的写回（writeback），无论其由自然逐出（Natural eviction）引起还是由缓存维护指令引起。
>
> - 不允许被聚集的内存读取效应从端点（endpoint）获取其数据。通常，该端点是外设或物理内存。
>
> - Arm 架构仅定义程序员可见的行为。因此，对于一个不需要外设或底层存储观察到程序简单顺序执行所产生的事务数量、类型和大小的地方，也可以执行聚集。

Effective-Device-nG 效应  
若以下全部条件成立，则效应 E<sub>1</sub> 是一个 *Effective-Device-nG 效应*：

- E<sub>1</sub> 访问的是具有非聚集（non-Gathering）属性的 Device 内存。

- E<sub>1</sub> 不是由内存拷贝指令（Memory Copy instruction）或内存置位指令（Memory Set instruction）产生的。

- E<sub>1</sub> 所访问的位置，其外设或底层存储的程序员模型要求该外设或底层存储观察到程序简单顺序执行所产生的显式内存效应（Explicit Memory Effects）的数量、类型和大小。

- E<sub>1</sub> 所访问的内存位置不存在被映射为 Normal Write-Back 内存的别名（alias）。

Effective-Uncacheable 效应  
若以下全部条件成立，则内存效应 E<sub>1</sub> 是一个 *Effective-Uncacheable 效应*：

- 以下任一条件成立：

  - E<sub>1</sub> 访问的是 Device 内存。

  - E<sub>1</sub> 访问的是 Normal Non-cacheable 内存。

- E<sub>1</sub> 所访问的位置，其外设或底层存储的程序员模型要求该外设或底层存储观察到程序简单顺序执行所产生的显式内存效应的数量、类型和大小。

- E<sub>1</sub> 所访问的内存位置不存在被映射为 Normal Write-Back 内存的别名。

若以下任一条件成立，则不允许在内存效应 E<sub>1</sub> 与内存效应 E<sub>2</sub> 之间进行聚集：

- 以下全部条件成立：

  - E<sub>1</sub> 是一个 Effective-Device-nG 效应。

  - E<sub>1</sub> 和 E<sub>2</sub> 访问同一位置。

  - E<sub>1</sub> 和 E<sub>2</sub> 由不同的指令产生。

  - E<sub>2</sub> 是一个 Effective-Device-nG 效应。

- 以下全部条件成立：

  - 以下任一条件成立：

    - E<sub>1</sub> 是一个 Effective-Device-nG 效应。

    - E<sub>2</sub> 是一个 Effective-Device-nG 效应。

  - E<sub>1</sub> 和 E<sub>2</sub> 访问不同的位置。

  - E<sub>1</sub> 和 E<sub>2</sub> 由不同的指令产生。

- 以下全部条件成立：

  - E<sub>1</sub> 是一个 Effective-Uncacheable 效应。

  - E<sub>2</sub> 是一个 Effective-Uncacheable 效应。

  - 以下任一条件成立：

    - E<sub>1</sub> Barrier-ordered-before E<sub>2</sub>。

    - E<sub>1</sub> DSB-ordered-before E<sub>2</sub>。

- 以下全部条件成立：

  - E<sub>1</sub> 由一条 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-387-ST64BV?lang=en#isa_st64bv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-387-ST64BV?lang=en#isa_st64bv">ST64BV</a> 或 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-388-ST64BV0?lang=en#isa_st64bv0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-388-ST64BV0?lang=en#isa_st64bv0">ST64BV0</a> 指令产生。

  - E<sub>1</sub> 和 E<sub>2</sub> 由不同的指令产生。

- 以下全部条件成立：

  - E<sub>2</sub> 由一条 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-387-ST64BV?lang=en#isa_st64bv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-387-ST64BV?lang=en#isa_st64bv">ST64BV</a> 或 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-388-ST64BV0?lang=en#isa_st64bv0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-388-ST64BV0?lang=en#isa_st64bv0">ST64BV0</a> 指令产生。

  - E<sub>1</sub> 和 E<sub>2</sub> 由不同的指令产生。

- 以下全部条件成立：

  - E<sub>1</sub> 由一条 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-386-ST64B?lang=en#isa_st64b" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-386-ST64B?lang=en#isa_st64b">ST64B</a> 指令产生。

  - E<sub>1</sub> 是一个 Effective-Uncacheable 效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - E<sub>2</sub> 是一个内存写入效应。

  - E<sub>2</sub> 是一个 Effective-Uncacheable 效应。

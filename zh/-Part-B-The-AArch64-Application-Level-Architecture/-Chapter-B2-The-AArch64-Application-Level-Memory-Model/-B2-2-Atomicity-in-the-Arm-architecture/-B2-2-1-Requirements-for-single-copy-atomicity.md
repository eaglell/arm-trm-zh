##### ​B2.2.1 单拷贝原子性的要求

##### B2.2.1 单拷贝原子性的要求

对于由某个异常级别（Exception level）产生的显式内存效应，适用以下规则：

- 由加载单个通用寄存器的加载指令产生的、且与指令中读取的大小对齐的读取是单拷贝原子的。

- 由存储单个通用寄存器的存储指令产生的、且与指令中写入的大小对齐的写入是单拷贝原子的。

- 由向两个通用寄存器加载的 Load Pair 指令产生的、且与每个被加载寄存器的加载大小对齐的读取，被视为两次单拷贝原子读取，每个被加载的寄存器各一次。

- 由从两个通用寄存器存储的 Store Pair 指令产生的、且与每个被存储寄存器的存储大小对齐的写入，被视为两次单拷贝原子写入，每个被存储的寄存器各一次。

- 如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lscp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lscp">FEAT_LSCP</a>，由 `LDAP` 或 `LDAPP` 产生的 16 字节读取是单拷贝原子的，前提是目标地址按 16 字节对齐，且目标内存位置为 Normal Inner Write-Back、Outer Write-Back Cacheable、Shareable 内存。

- 如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lscp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lscp">FEAT_LSCP</a>，由 `STLP` 产生的 16 字节写入是单拷贝原子的，前提是目标地址按 16 字节对齐，且目标内存位置为 Normal Inner Write-Back、Outer Write-Back Cacheable、Shareable 内存。

- 由两个 32 位数量构成的 Load-Exclusive Pair 指令和由 32 位数量构成的 Store-Exclusive Pair 指令是单拷贝原子的。

- 当使用两个 64 位数量的 Load-Exclusive/Store-Exclusive 指令对中的 Store-Exclusive 成功时，它会引起对被更新的整个内存位置的单拷贝原子更新。

  > #### Note
  >
  > 要原子地加载两个 64 位数量，可执行一次读出并写回相同值的 Load-Exclusive pair/Store-Exclusive pair 序列，且其中 Store-Exclusive pair 成功，然后使用 Load-Exclusive pair 读出的值。

- 在转换表遍历（translation table walk）产生对转换表项的读取时，该读取是单拷贝原子的。

- 关于指令取指的原子性，参见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-2-Atomicity-in-the-Arm-architecture/-B2-2-5-Concurrent-modification-and-execution-of-instructions--CMODX-?lang=en#chdhajid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-2-Atomicity-in-the-Arm-architecture/-B2-2-5-Concurrent-modification-and-execution-of-instructions--CMODX-?lang=en#chdhajid">指令的并发修改与执行</a>。

- 对 SIMD 和浮点寄存器的、单个 64 位或更小数量且与被加载数量的大小对齐的读取，被视为单拷贝原子读取。

- 从 SIMD 和浮点寄存器的、单个 64 位或更小数量且与被存储数量的大小对齐的写入，被视为单拷贝原子写入。

- 对 SIMD 和浮点寄存器的、由 64 位或更小元素构成的元素或结构读取（Element or Structure Reads），其中每个元素都与被加载元素的大小对齐，每个元素都被视为一次单拷贝原子读取。

- 从 SIMD 和浮点寄存器的、由 64 位或更小元素构成的元素或结构写入（Element or Structure Writes），其中每个元素都与被存储元素的大小对齐，每个元素都被视为一次单拷贝原子存储。

- 对 SIMD 和浮点寄存器的、在内存中按 64 位对齐的 128 位值的读取，被视为一对单拷贝原子的 64 位读取。

- 从 SIMD 和浮点寄存器的、在内存中按 64 位对齐的 128 位值的写入，被视为一对单拷贝原子的 64 位写入。

- 如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_ls64wb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_ls64wb">FEAT_LS64WB</a>，当以下两个条件都为真时，由 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-233-LDP--SIMD-FP-?lang=en#isa_ldp_fpsimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-233-LDP--SIMD-FP-?lang=en#isa_ldp_fpsimd">LDP (SIMD&amp;FP)</a> 或 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-390-STP--SIMD-FP-?lang=en#isa_stp_fpsimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-390-STP--SIMD-FP-?lang=en#isa_stp_fpsimd">STP (SIMD&amp;FP)</a> 指令对两个 128 位 SIMD 和浮点寄存器的访问，被视为一次单拷贝原子的 256 位访问：

  - 该访问在内存中按 32 字节对齐。

  - 该访问是对 Normal Inner Write-Back、Outer Write-Back Cacheable、Shareable 内存的访问。

- SVE 谓词化（predicated）加载和存储指令对 64 位或更小的元素，具有与 SIMD 加载和存储指令相同的单拷贝原子性保证。

- 对按 64 位对齐的 128 位元素的 SVE 谓词化加载或存储，被视为一对 64 位的单拷贝原子访问。

- SVE 非谓词化（unpredicated）加载和存储指令以一系列字节访问的形式执行。

- SVE 非谓词化加载和存储指令不保证任何大于一个字节的访问会以单拷贝原子访问的形式执行。

- 当实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_ls64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_ls64">FEAT_LS64</a> 时，对在内存中按 64 字节对齐的 64 字节值的单拷贝原子加载，被视为从目标地址的一次 64 字节原子读取。

- 当实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_ls64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_ls64">FEAT_LS64</a> 时，对在内存中按 64 字节对齐的 64 字节值的单拷贝原子存储，被视为向目标地址的一次 64 字节原子写入。

- 对于非对齐内存访问，其单拷贝原子性在 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-8-Alignment-support/-B2-8-2-Alignment-of-data-accesses?lang=en#chdffegj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-8-Alignment-support/-B2-8-2-Alignment-of-data-accesses?lang=en#chdffegj">数据访问的对齐</a> 中描述。

- 由原子指令产生的读取和写入在数据访问的整体大小上是单拷贝原子的。

- Memory Copy 和 Memory Set 指令以一系列字节访问的形式执行。

<!-- -->

<!-- -->

架构上禁止单拷贝原子的内存效应因缓存而失去其单拷贝原子属性。例如，由一次 64 位单拷贝原子显式写效应弄脏的缓存行的写回，其执行方式不得使观察者（Observer）能够观察到这 64 位中的一部分而非全部。

所有其他内存访问都被视为对字节的访问流，架构不确保对不同字节的访问之间存在任何原子性。

对任意字节的所有访问都是单拷贝原子的。

> #### Note
>
> 在 AArch64 状态下，来自 `DC ZVA` 的内存访问不具有任何大于单个字节数量的单拷贝原子性。

如果根据这些规则，一条指令作为一系列访问来执行，则在该序列期间可以接受异常（包括中断），无论所访问的内存类型如何。如果这些异常中有任何一个使用其首选返回地址返回，则产生该访问序列的指令会被重新执行，因此在接受异常之前执行的任何访问都会被重复。另见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#beibbfcf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#beibbfcf">在多访问加载或存储期间接受异步异常</a>。

> #### Note
>
> 这些多访问指令的异常行为意味着，它们不适合用于以软件同步为目的的内存写入。

###### B2.2.1.1 Armv8.4 中单拷贝原子性的变化

除了上文列出的单拷贝原子性要求之外：

在 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_lrcpc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_lrcpc">FEAT_LRCPC</a>、<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_lrcpc2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_lrcpc2">FEAT_LRCPC2</a> 或 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_lrcpc3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_lrcpc3">FEAT_LRCPC3</a> 中引入的指令，在以下所有条件都为真时是单拷贝原子的：

- 被访问的所有字节都位于同一个按 16 字节对齐的 16 字节数据量内。

- 访问是对 Normal Inner Write-Back、Outer Write-Back Cacheable、Shareable 内存的访问。

如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_lse2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_lse2">FEAT_LSE2</a>，所有加载和存储在以下所有条件都为真时是单拷贝原子的：

- 访问相对其数据大小是非对齐的，但被访问的所有字节都位于一个按 16 字节对齐的 16 字节数据量内。

- 访问是对 Normal Inner Write-Back、Outer Write-Back Cacheable、Shareable 内存的访问。

如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_lse2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_lse2">FEAT_LSE2</a>，加载或存储两个 64 位寄存器的 `LDP`、`LDNP` 和 `STP` 指令在以下所有条件都为真时是单拷贝原子的：

- 整体内存访问按 16 字节对齐。

- 访问是对 Normal Inner Write-Back、Outer Write-Back Cacheable、Shareable 内存的访问。

如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_lse2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_lse2">FEAT_LSE2</a>，访问少于 16 字节的 `LDP`、`LDNP` 和 `STP` 指令在以下所有条件都为真时是单拷贝原子的：

- 被访问的所有字节都位于同一个按 16 字节对齐的 16 字节数据量内。

- 访问是对 Normal Inner Write-Back、Outer Write-Back Cacheable、Shareable 内存的访问。

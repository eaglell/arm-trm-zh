##### ​B2.8.2 数据访问的对齐

##### B2.8.2 数据访问的对齐

当执行加载或存储单个或多个寄存器的指令时，如果适用于当前异常级别的 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.A 的值为 1，则在满足以下任一条件时会产生对齐错误（Alignment fault）：

- 对于 Load-Exclusive、Store-Exclusive 和 Atomic（原子）指令，被访问的地址未按整体访问大小对齐。

- 对于所有其他指令，被访问的地址未按被访问数据元素的大小对齐。

如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_lse2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_lse2">FEAT_LSE2</a>，不具有独占或原子行为的 Load-Acquire/Store-Release 指令在满足以下所有条件时会产生对齐错误：

- 内存访问的全部字节并非都位于按 16 字节对齐的一个 16 字节数量内。

- 适用于当前异常级别的 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.nAA 的值为 0。

对于对任何类型 Device 内存的未对齐访问：

- 如果内存位置不支持未对齐访问，则会产生对齐错误。

- 如果内存位置支持未对齐访问，则在对同一位置的相同访问若针对 Normal 内存则不会产生对齐错误的情况下，该访问是否产生对齐错误为 <span class="small">IMPLEMENTATION DEFINED</span>。

对于 Tag store、Tag and Data store 以及 `SETG*` Memory Copy 和 Memory Set 指令，如果 Xn 不是 Tag 粒度（Tag Granule）的倍数，则会产生对齐错误。

###### B2.8.2.1 对 Normal 内存的未对齐访问

对 Normal 内存进行未对齐访问的行为取决于以下所有因素：

- 引起内存访问的指令。

- 被访问内存的内存属性。

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.{A, nAA} 的值。

- 是否实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_lse2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_lse2">FEAT_LSE2</a>。

**B2.8.2.1.1 单个或多个寄存器的加载与存储**

对于所有加载或存储单个或多个寄存器的指令，但不包括 Load-Exclusive、Store-Exclusive、Load-Acquire/Store-Release、Atomic、Tag store、Tag and Data store 以及 `SETG*` Memory Copy 和 Memory Set 指令，如果被访问的地址未按被访问数据元素的大小对齐，则：

当适用于当前异常级别的 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.A 的值为 1 时，会产生对齐错误。

当适用于当前异常级别的 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.A 的值为 0 时：

- 执行未对齐访问。

- 如果未实现 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_lse2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_lse2">FEAT_LSE2</a>，则除字节访问级别外，不保证该访问是单拷贝原子（single-copy atomic）的。

- 如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_lse2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_lse2">FEAT_LSE2</a>：

  - 如果内存访问的全部字节都位于按 16 字节对齐的一个 16 字节数量内，并且访问的是 Normal Inner Write-Back、Outer Write-Back Cacheable、Shareable 内存，则该内存访问是单拷贝原子的。对于 `LDNP`、`LDP` 或 `STP` 指令，整个内存访问将是单拷贝原子的。

  - 如果被访问内存的全部字节并非都位于按 16 字节对齐的一个 16 字节数量内，或者访问的不是 Normal Inner Write-Back、Outer Write-Back Cacheable、Shareable 内存，则除字节访问级别外，不保证该访问是单拷贝原子的。

对于这些指令，未对齐访问的定义基于被访问元素的大小，而不是内存访问的整体大小。这会影响 SIMD 和 SVE 的元素与结构加载和存储，也会影响 load/store 指令对（pair）指令。

对于带谓词的 SVE 向量元素和结构加载或存储指令，对齐检查基于内存元素访问大小，而不是向量元素大小。

对于带谓词的 SVE 向量元素和结构加载或存储指令，*非活动元素（Inactive elements）*不会引起对齐错误。

对于不带谓词的 SVE 向量寄存器加载或存储指令，基址会进行 16 字节对齐检查。

对于不带谓词的 SVE 谓词寄存器加载或存储指令，基址会进行 2 字节对齐检查。

**B2.8.2.1.2 Load-Exclusive/Store-Exclusive 和 Atomic 指令**

如果未实现 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_lse2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_lse2">FEAT_LSE2</a> 且适用于当前异常级别的 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.A 的值为 0，则 Load-Exclusive/Store-Exclusive 和 Atomic 指令（包括具有 acquire 或 release 语义的指令）在被访问地址未按整体访问大小对齐时会产生对齐错误。

如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_lse2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_lse2">FEAT_LSE2</a>，则：

- 如果内存访问的全部字节都位于按 16 字节对齐的一个 16 字节数量内，并且访问的是 Normal Inner Write-Back、Outer Write-Back Cacheable、Shareable 内存，则执行未对齐访问。

- 如果内存访问的全部字节并非都位于按 16 字节对齐的一个 16 字节数量内，或者内存访问的不是 Normal Inner Write-Back、Outer Write-Back Cacheable、Shareable 内存，则属于 <span class="small">CONSTRAINED UNPREDICTABLE</span>，为以下二者之一的选择：

  - 执行满足该指令全部语义的未对齐访问。

  - 产生对齐错误。

在执行内存访问的情况下，该访问是单拷贝原子的。

对于这些指令，未对齐访问的定义基于整体访问大小。

如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_ls64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_ls64">FEAT_LS64</a>，当单拷贝原子的 64 字节指令访问未按 64 字节对齐的内存位置时，无论 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.A 的值为何，总会发生对齐错误。

如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_the" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_the">FEAT_THE</a>，Read-Check-Write 指令 `RCW` 和 Read-Check-Write Software 指令 `RCWS` 在被访问地址未按整体访问大小对齐时会产生对齐错误，无论 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.A 的值为何。

**B2.8.2.1.3 非原子的 Load-Acquire/Store-Release 指令**

对于不具有独占或原子行为的 Load-Acquire/Store-Release 指令，当被访问地址未按被访问数据元素的大小对齐且适用于当前异常级别的 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.A 的值为 0 时：

如果未实现 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_lse2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_lse2">FEAT_LSE2</a>，则这些指令会产生对齐错误。

如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_lse2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_lse2">FEAT_LSE2</a>，则：

- 如果内存访问的不是 Normal Inner Write-Back、Outer Write-Back Cacheable、Shareable 内存，则属于 <span class="small">CONSTRAINED UNPREDICTABLE</span>，为以下二者之一的选择：

  - 执行未对齐访问，除字节访问级别外不保证其为单拷贝原子的。

  - 产生对齐错误。

- 如果内存访问的全部字节并非都位于按 16 字节对齐的一个 16 字节数量内，且适用于当前异常级别的 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.nAA 的值为 1，则执行未对齐访问，除字节访问级别外不保证其为单拷贝原子的。

在这种情况下，执行的访问满足该指令的全部语义，但架构并未定义由单条指令定义的访问中各不同事务之间的相对顺序。

- 如果内存访问的全部字节都位于按 16 字节对齐的一个 16 字节数量内，并且访问的是 Normal Inner Write-Back、Outer Write-Back Cacheable、Shareable 内存，则执行满足该指令全部语义的未对齐访问。

> #### 注
>
> - 与自然对齐的访问相比，未对齐访问通常需要额外的周期才能完成。
>
> - 在字节级别以上不是单拷贝原子的操作，可能在它所作的任何一次内存访问上中止，也可能在多于一次访问上中止。这意味着跨越页边界的未对齐访问可能在页边界的任意一侧产生中止。

**B2.8.2.1.4 Memory Copy 和 Memory Set 指令**

对于 `SETG*` 指令：

- 无论 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.A 的值为何，都会进行对齐检查。

- 如果 Xn 不是 16 的倍数，则会产生对齐错误。

- 如果 Xd 未按 16 的倍数对齐，则会产生对齐错误。

更多信息请参见各条 `SETG*` 指令的描述。

**B2.8.2.1.5 Tag 加载和存储指令**

对于 Tag store 以及 Tag and Data store 指令：

- 无论 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.A 的值为何，都会进行对齐检查。

- 如果 Xn 不是 Tag 粒度的倍数，则会产生对齐错误。

Tag load 指令和 Bulk Allocation 标签访问指令会自动将地址对齐到 Tag 粒度的倍数。

##### ​B2.2.6 使用原子指令时可能的实现限制

##### B2.2.6 使用原子指令时可能的实现限制

在某些实现中，且对某些内存类型而言，原子性的属性只能由 PE 之外的功能来满足。某些系统实现可能不支持对所有内存区域使用原子指令。特别是，这可能适用于：

- 系统中不支持硬件缓存一致性的任何类型的内存。

- 在确实支持硬件缓存一致性的实现中的 Device 内存、Non-cacheable 内存或被视为 Non-cacheable 的内存。

在此类实现中，由系统定义：

- 原子指令相对于访问内存的其他代理（agent）是否是原子的。

- 如果原子指令相对于访问内存的其他代理是原子的，该性质适用于哪些地址范围或内存类型。

实现可以选择将哪种内存类型视为 Non-cacheable。

架构上保证原子指令为原子的内存类型为：

- Inner Shareable、Inner Write-Back、Outer Write-Back 的 Normal 内存。

- Outer Shareable、Inner Write-Back、Outer Write-Back 的 Normal 内存。

架构仅要求以这种方式映射的<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babifjhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babifjhi">常规内存（Conventional memory）</a>支持该功能。

如果原子指令相对于访问内存的其他代理不是原子的，则对此类位置执行原子指令可能具有以下一个或多个效应：

- 该指令产生一个同步外部中止（External abort）。

- 该指令产生一个系统错误（System Error）中断。

- 该指令产生一个 <span class="small">IMPLEMENTATION DEFINED</span> <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU 故障</a>，使用 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a>.DFSC = `110101` 的数据中止故障状态码报告。

  对于 EL1&0 转换机制（translation regime），如果原子指令因第一阶段转换中定义的内存类型而不受支持，或第二阶段转换未启用，则该异常是第一阶段中止并被取到 EL1。否则，该异常是第二阶段中止并被取到 EL2。

- 该指令被视为 `NOP`。

- 指令被执行，但不保证内存访问相对于访问内存的其他代理是原子执行的。在这种情况下，该指令还可能产生一个系统错误中断。

系统实现可能在与其他原子指令所支持的 Device 和 Non-cacheable 内存区域不同的区域上，支持原子浮点内存操作指令。

##### ​B1.5.3 YIELD 指令

##### B1.5.3 YIELD 指令

`YIELD` 指令提供一个提示（hint），表明某线程所执行的任务不重要，可以让出执行资源，参见 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-513-YIELD?lang=en#isa_yield" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-513-YIELD?lang=en#isa_yield">YIELD</a>。该机制可用于提升对称多线程（*Symmetric Multithreading*，SMT）或对称多处理（*Symmetric Multiprocessing*，SMP）系统的整体性能。

可能使用 `YIELD` 指令的示例包括：处于自旋锁（spin-lock）中的线程，或者 SMP 系统中侦听位（snoop bit）的仲裁优先级被修改的场合。`YIELD` 指令允许在 SMT 与 SMP 系统之间实现二进制兼容。

`YIELD` 指令是一条 `NOP` 提示指令。

`YIELD` 指令在单线程系统中没有效果，但此类系统的开发者可以使用该指令来标记其预期用途，以便将来迁移到多处理器或多线程系统。操作系统可以在需要让出提示的地方使用 `YIELD`，因为已知在没有实现收益的情况下它会被当作 NOP 处理。

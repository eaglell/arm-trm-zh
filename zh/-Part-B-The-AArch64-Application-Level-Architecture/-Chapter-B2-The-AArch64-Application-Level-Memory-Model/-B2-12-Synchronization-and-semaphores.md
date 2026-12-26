#### ​B2.12 同步与信号量

#### B2.12 同步与信号量

Armv8 使用*同步原语*（synchronization primitives）提供共享内存的非阻塞同步。本节中有关同步原语内存访问的信息，既适用于对 Normal 内存的访问，也适用于对任意类型 Device 内存的访问。

> #### 注
>
> Armv8 同步原语的使用在多处理系统设计中具有可伸缩性。

<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores?lang=en#tbl_chddchab" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores?lang=en#tbl_chddchab">表 B2-2</a> 展示了同步原语及相关的 `CLREX` 指令。

<div>

| 事务大小 | 附加语义 | Load-Exclusive<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores?lang=en#fn_tbl_chddchab_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores?lang=en#fn_tbl_chddchab_a"><sup>a</sup></a> | Store-Exclusive<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores?lang=en#fn_tbl_chddchab_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores?lang=en#fn_tbl_chddchab_a"><sup>a</sup></a> | 其他<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores?lang=en#fn_tbl_chddchab_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores?lang=en#fn_tbl_chddchab_a"><sup>a</sup></a> |
|---|---|---|---|---|
| 字节 | \- | `LDXRB` | `STXRB` | \- |
|  | Load-Acquire/Store-Release | `LDAXRB` | `STLXRB` | \- |
| 半字 | \- | `LDXRH` | `STXRH` | \- |
|  | Load-Acquire/Store-Release | `LDAXRH` | `STLXRH` | \- |
| 寄存器<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores?lang=en#fn_tbl_chddchab_b" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores?lang=en#fn_tbl_chddchab_b"><sup>b</sup></a> | \- | `LDXR` | `STXR` | \- |
|  | Load-Acquire/Store-Release | `LDAXR` | `STLXR` | \- |
| 寄存器对<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores?lang=en#fn_tbl_chddchab_b" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores?lang=en#fn_tbl_chddchab_b"><sup>b</sup></a> | \- | `LDXP` | `STXP` | \- |
|  | Load-Acquire/Store-Release | `LDAXP` | `STLXP` | \- |
| 无 | Clear-Exclusive | \- | \- | `CLREX` |

表 B2-2 同步原语及相关指令，A64 指令集

<div>

<span id="fn_tbl_chddchab_a">a.</span> A64 指令集中的指令。

<span id="fn_tbl_chddchab_b">b.</span> 寄存器指令在访问 X 寄存器时操作一个双字（doubleword），在访问 W 寄存器时操作一个字（word）。寄存器对指令在访问 X 寄存器时操作两个双字，在访问 W 寄存器时操作两个字。

</div>

</div>

除显示 `CLREX` 指令的行外，同一行中的两条指令构成一个 Load-Exclusive/Store-Exclusive 指令对。使用 Load-Exclusive/Store-Exclusive 指令对访问不出错的内存地址 *x* 的模型为：

- Load-Exclusive 指令从内存地址 *x* 读取一个值。

- 相应的 Store-Exclusive 指令只有在没有其他观察者、进程或线程对地址 *x* 执行更近的存储时，才能成功写回内存地址 *x*。Store-Exclusive 指令返回一个状态位，指示该写内存是否成功。

Load-Exclusive 指令将一小块内存标记为独占访问。被标记块的大小是 <span class="small">IMPLEMENTATION DEFINED</span> 的，参见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-3-Marking-and-the-size-of-the-marked-memory-block?lang=en#chddhajh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-3-Marking-and-the-size-of-the-marked-memory-block?lang=en#chddhajh">标记与被标记内存块的大小</a>。对被标记块中任何地址的 Store-Exclusive 指令会清除该标记。

> #### 注
>
> 在本节中，术语 PE 包括任何能够产生 Load-Exclusive 或 Store-Exclusive 指令的观察者。

以下各节提供更多信息：

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-1-Exclusive-access-instructions-and-Non-shareable-memory-locations?lang=en#chdhgdhh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-1-Exclusive-access-instructions-and-Non-shareable-memory-locations?lang=en#chdhgdhh">独占访问指令与不可共享内存位置</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-2-Exclusive-access-instructions-and-Shareable-memory-locations?lang=en#chdjbcef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-2-Exclusive-access-instructions-and-Shareable-memory-locations?lang=en#chdjbcef">独占访问指令与可共享内存位置</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-3-Marking-and-the-size-of-the-marked-memory-block?lang=en#chddhajh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-3-Marking-and-the-size-of-the-marked-memory-block?lang=en#chddhajh">标记与被标记内存块的大小</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-4-Context-switch-support?lang=en#f8cihicaij" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-4-Context-switch-support?lang=en#f8cihicaij">上下文切换支持</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-5-Load-Exclusive-and-Store-Exclusive-instruction-usage-restrictions?lang=en#chdhffei" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-5-Load-Exclusive-and-Store-Exclusive-instruction-usage-restrictions?lang=en#chdhffei">Load-Exclusive 与 Store-Exclusive 指令使用限制</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-6-Use-of-WFE-and-SEV-instructions-by-spin-locks?lang=en#chdfgcgi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-6-Use-of-WFE-and-SEV-instructions-by-spin-locks?lang=en#chdfgcgi">自旋锁对 WFE 和 SEV 指令的使用</a>。

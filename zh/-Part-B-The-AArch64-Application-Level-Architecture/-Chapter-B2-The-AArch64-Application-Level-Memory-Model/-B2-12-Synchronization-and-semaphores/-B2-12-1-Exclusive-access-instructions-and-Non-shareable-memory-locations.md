##### ​B2.12.1 独占访问指令与 Non-shareable 内存位置

##### B2.12.1 独占访问指令与 Non-shareable 内存位置

对于可共享性属性为 Non-shareable 的内存位置，独占访问指令依赖于*本地独占监视器（local Exclusives monitor）*或称*本地监视器（local monitor）*，它标记由该 PE 执行的任何 Load-Exclusive 指令所产生的显式内存读取效应的地址。

Load-Exclusive 指令执行一次从内存的加载，并且：

- 执行的 PE 将该物理内存地址标记为独占访问。

- 执行的 PE 的本地监视器转换到独占访问（Exclusive Access）状态。

Store-Exclusive 指令执行一次到内存的条件存储，该存储取决于本地监视器的状态：

如果本地监视器处于独占访问状态  
- 如果 Store-Exclusive 指令的显式内存写入效应的地址与由于执行较早的 Load-Exclusive 指令而在监视器中被标记的地址相同，则存储发生。否则，存储是否发生是 <span class="small">IMPLEMENTATION DEFINED</span> 的。

- 一个状态值被返回到某个寄存器：

  - 如果存储发生了，则状态值为 0。

  - 否则，状态值为 1。

- 执行的 PE 的本地监视器转换到开放访问（Open Access）状态。

当独占监视器处于独占访问状态时，该监视器是*置位（set）*的。

如果本地监视器处于开放访问状态  
- 不发生存储。

- 状态值 1 被返回到某个寄存器。

- 本地监视器保持在开放访问状态。

当独占监视器处于开放访问状态时，该监视器是*清除（clear）*的。

Store-Exclusive 指令定义了状态值返回到哪个寄存器。

当 PE 使用除 Store-Exclusive 指令以外的任何指令进行写入时：

- 如果写入的 PA 未被其本地监视器标记为独占访问，且该本地监视器处于独占访问状态，则该写入是否影响本地监视器的状态是 <span class="small">IMPLEMENTATION DEFINED</span> 的。

- 如果写入的 PA 已被其本地监视器标记为独占访问，则该写入是否影响本地监视器的状态是 <span class="small">IMPLEMENTATION DEFINED</span> 的。

如果对已标记 PA 的存储是由非导致该 PA 被标记的另一个观察者执行的，则该存储是否导致本地监视器中的标记被清除是 <span class="small">IMPLEMENTATION DEFINED</span> 的。

<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-1-Exclusive-access-instructions-and-Non-shareable-memory-locations?lang=en#fig_chddefbg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-1-Exclusive-access-instructions-and-Non-shareable-memory-locations?lang=en#fig_chddefbg">图 B2-4</a> 展示了本地监视器的状态机以及图中所示每个操作的影响。

<div id="fig_chddefbg" class="documents-fignone">

<div>

<span class="documents-figcap">图 B2-4 本地监视器状态机图</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89bcf?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89bcf" alt="Local monitor state machine diagram" />

</div>

关于标记的更多信息，参见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-3-Marking-and-the-size-of-the-marked-memory-block?lang=en#chddhajh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-3-Marking-and-the-size-of-the-marked-memory-block?lang=en#chddhajh">标记与被标记内存块的大小</a>。

> #### Note
>
> 对于本地监视器状态机（如 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-1-Exclusive-access-instructions-and-Non-shareable-memory-locations?lang=en#fig_chddefbg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-1-Exclusive-access-instructions-and-Non-shareable-memory-locations?lang=en#fig_chddefbg">图 B2-4</a> 所示）：
>
> - 本地监视器的 <span class="small">IMPLEMENTATION DEFINED</span> 选项与按如下方式构造的本地监视器相一致：它不保存任何 PA，而是将任何访问视为与前一条 Load-Exclusive 指令的地址相匹配。
>
> - 本地监视器的实现可以不感知来自其他 PE 的 Load-Exclusive 和 Store-Exclusive 指令。
>
> - 架构不要求另一个 PE 的非 Load-Exclusive 加载指令对本地监视器有任何影响。
>
> - 当 `Store` 或 `StoreExcl` 来自另一个观察者时，是否发生从独占访问状态到开放访问状态的转换是 <span class="small">IMPLEMENTATION DEFINED</span> 的。

###### B2.12.1.1 推测执行导致的本地监视器状态变化

架构允许本地监视器因推测（speculation）或某些其他原因而转换到开放访问状态。这是对由 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-1-Exclusive-access-instructions-and-Non-shareable-memory-locations?lang=en#fig_chddefbg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-1-Exclusive-access-instructions-and-Non-shareable-memory-locations?lang=en#fig_chddefbg">图 B2-4</a> 中所示操作的架构执行所导致的到开放访问状态转换的补充。

实现必须确保：

- 除了由于 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-1-Exclusive-access-instructions-and-Non-shareable-memory-locations?lang=en#fig_chddefbg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-1-Exclusive-access-instructions-and-Non-shareable-memory-locations?lang=en#fig_chddefbg">图 B2-4</a> 中所示操作之一的架构执行之外，不能观察到本地监视器转换到独占访问状态。

- 本地监视器到开放访问状态的、非由 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-1-Exclusive-access-instructions-and-Non-shareable-memory-locations?lang=en#fig_chddefbg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores/-B2-12-1-Exclusive-access-instructions-and-Non-shareable-memory-locations?lang=en#fig_chddefbg">图 B2-4</a> 中所示操作的架构执行所导致的任何转换，都不得无限期地延迟执行的前向进展（forward progress）。

##### ​B2.6.8 跟踪同步
屏障

##### B2.6.8 跟踪同步屏障

`TSB` 指令是一条屏障指令，用于保持由于跟踪操作（trace operation）而产生的对系统寄存器的访问与其他对相同寄存器的访问之间的相对顺序。

跟踪操作是指，当实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_trf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_trf">FEAT_TRF</a> 并启用该特性时，跟踪单元为某条指令生成跟踪的操作。

不要求 `TSB` 指令相对于其他指令按程序顺序执行，这包括相对于其他跟踪指令被重排。需要一个或多个上下文同步事件（Context synchronization event）来确保 `TSB` 指令按必要的顺序执行。

如果在某个上下文同步事件与某个 `TSB` 操作之间生成了跟踪，则这些跟踪操作可能相对于该 `TSB` 操作被重排，因此可能未被同步。

以下情形使用 `TSB` 操作来同步：

- 若以下全部条件为真，则对系统寄存器的直接写入 B 排序在被跟踪指令 A 的跟踪操作对同一寄存器的间接读取或间接写入之后：

  - A 在程序顺序上位于上下文同步事件 C 之前执行。

  - C 在程序顺序上位于 `TSB` 操作 T 之前。

  - B 在程序顺序上位于 T 之后执行。

- 若以下全部条件为真，则对系统寄存器的直接读取 B 排序在被跟踪指令 A 的跟踪操作对同一寄存器的间接写入之后：

  - A 在程序顺序上位于上下文同步事件 C1 之前执行。

  - C1 在程序顺序上位于 `TSB` 操作 T 之前。

  - T 在程序顺序上位于第二个上下文同步事件 C2 之前执行。

  - B 在程序顺序上位于 C2 之后执行。

若以下全部条件为真，则不需要 `TSB` 操作来确保对系统寄存器的直接写入 B 排序在被跟踪指令 A 的跟踪操作对同一寄存器的间接读取或间接写入之前：

- A 在程序顺序上位于上下文同步事件 C 之后执行。

- B 在程序顺序上位于 C 之前执行。

若实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_trbe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_trbe">FEAT_TRBE</a>，则本节中的要求会被扩展。

参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit?lang=en#mdsec_trace_synch" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit?lang=en#mdsec_trace_synch">同步与跟踪缓冲单元</a>。

`TSB` 指令操作的伪代码函数为 <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-773-TraceSynchronizationBarrier?lang=en#asl_func_tracesynchronizationbarrier_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-773-TraceSynchronizationBarrier?lang=en#asl_func_tracesynchronizationbarrier_0"><code>TraceSynchronizationBarrier</code></a>`()`.

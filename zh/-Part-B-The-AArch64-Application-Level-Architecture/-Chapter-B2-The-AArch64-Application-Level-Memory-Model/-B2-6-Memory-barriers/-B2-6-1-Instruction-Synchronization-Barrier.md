##### ​B2.6.1 指令同步
屏障

##### B2.6.1 指令同步屏障

`ISB` 指令确保所有在程序顺序上位于 `ISB` 指令之后的指令，都是在 `ISB` 指令完成之后才从缓存或内存中取指的。使用 `ISB` 可以确保在 `ISB` 之前执行的上下文变更操作（context-changing operation）的效果，对在 `ISB` 指令之后取指的指令可见。需要插入 `ISB` 指令以确保操作效果对之后取指的指令可见的上下文变更操作示例有：

- 已完成的缓存和 TLB 维护指令。

- 对系统寄存器的更改。

任何在程序顺序上位于 `ISB` 指令之后的上下文变更操作，只有在 `ISB` 执行之后才会生效。

`ISB` 操作的伪代码函数为 <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-639-InstructionSynchronizationBarrier?lang=en#asl_func_instructionsynchronizationbarrier_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-639-InstructionSynchronizationBarrier?lang=en#asl_func_instructionsynchronizationbarrier_0"><code>InstructionSynchronizationBarrier</code></a>`()`.

另见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-8-Pseudocode-description-of-general-memory-System-instructions/-D7-8-8-Memory-barriers?lang=en#chdhfihd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-8-Pseudocode-description-of-general-memory-System-instructions/-D7-8-8-Memory-barriers?lang=en#chdhfihd">内存屏障</a>。

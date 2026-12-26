##### ​B1.5.5 与调试相关的指令

##### B1.5.5 与调试相关的指令

<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-1-Exception-handling?lang=en#beidifii" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-1-Exception-handling?lang=en#beidifii">异常处理</a>提到了 `BRK` 指令，该指令生成 Breakpoint Instruction 异常。此外，在 AArch64 状态和 AArch32 状态下，`HLT` 指令会使 PE 停止执行并进入调试状态（Debug state）。这为使用 PE 外部调试器调试软件提供了一种机制，参见 <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H1-About-External-Debug?lang=en#chdhghgi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H1-About-External-Debug?lang=en#chdhghgi">关于外部调试</a>。

> #### 注
>
> 在 AArch32 状态下，早期版本的架构定义了 `DBG` 指令，可以向调试系统提供提示。该指令作为 `NOP` 执行。Arm 不推荐使用（deprecate）`DBG` 指令。

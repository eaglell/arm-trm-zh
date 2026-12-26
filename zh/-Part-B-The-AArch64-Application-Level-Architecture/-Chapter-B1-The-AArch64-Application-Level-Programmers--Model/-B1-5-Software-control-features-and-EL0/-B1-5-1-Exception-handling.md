##### ​B1.5.1 异常处理

##### B1.5.1 异常处理

在 Arm 架构中，异常（exception）会导致程序流的改变。异常处理程序的执行从高于 EL0 的异常级别（Exception level）开始，起始位置是与所取异常相关的一个已定义的向量（vector）。

异常包括：

- 中断。

- 内存系统中止（abort）。

- 因尝试执行 UNDEFINED 指令而产生的异常。

- 系统调用。

- 安全监视器（Secure monitor）或 Hypervisor 陷入（trap）。

- 调试异常。

<!-- -->

<!-- -->

异常处理的大部分细节对应用级软件不可见，相关描述见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model?lang=en#chdjhjjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model?lang=en#chdjhjjc">AArch64 系统级程序员模型</a>。

`SVC` 指令引发一个 Supervisor Call 异常。这为非特权软件向操作系统发起系统调用提供了一种机制。

`BRK` 指令生成一个 Breakpoint Instruction 异常。这为在同一 PE 上运行的调试器调试软件提供了一种机制，参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-7-Breakpoint-Instruction-exceptions?lang=en#bcgiehag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-7-Breakpoint-Instruction-exceptions?lang=en#bcgiehag">Breakpoint Instruction 异常</a>。

> #### 注
>
> `BRK` 指令仅在 A64 指令集中受支持。T32 和 A32 指令集中的等价指令是 `BKPT`。

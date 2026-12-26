##### ​G2.7.1 About Breakpoint Instruction
exceptions

##### G2.7.1 About Breakpoint Instruction exceptions

A *breakpoint* is an event that results from the execution of an instruction, based on either:

- The instruction address, the PE context, or both. This type of breakpoint is called a *hardware breakpoint.*

- The instruction itself. That is, the instruction is a *breakpoint instruction*. These can be included in the program that the PE executes. This type of breakpoint is called a *software breakpoint*.

*Breakpoint Instruction exceptions*, that this section describes, are software breakpoints. <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-8-Breakpoint-exceptions?lang=en#bgbdjajb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-8-Breakpoint-exceptions?lang=en#bgbdjajb">Breakpoint exceptions</a> describes hardware breakpoints.

There is no enable control for Breakpoint Instruction exceptions. They are always enabled, and cannot be masked.

A Breakpoint Instruction exception is generated whenever a breakpoint instruction is committed for execution, regardless of all of the following:

- The current Exception level.

- The current Security state.

- Whether the *debug target Exception level*, EL<sub>D</sub>, is using AArch64 or AArch32.

> #### Note
>
> - EL<sub>D</sub> is the Exception level that debug exceptions are targeting. See <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-3-The-debug-exception-enable-controls/-G2-3-1-Enabling-debug-exceptions?lang=en#beiecibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-3-The-debug-exception-enable-controls/-G2-3-1-Enabling-debug-exceptions?lang=en#beiecibb">Enabling debug exceptions</a>.
>
> - Debuggers using breakpoint instructions must be aware of the rules for concurrent modification and execution of instructions. See <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-2-Atomicity-in-the-Arm-architecture/-B2-2-5-Concurrent-modification-and-execution-of-instructions--CMODX-?lang=en#chdhajid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-2-Atomicity-in-the-Arm-architecture/-B2-2-5-Concurrent-modification-and-execution-of-instructions--CMODX-?lang=en#chdhajid">Concurrent modification and execution of instructions</a>.

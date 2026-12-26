##### ​0x000A, EXC_RETURN, Instruction
architecturally executed, Condition code check pass, exception
return

##### `0x000A`, EXC_RETURN, Instruction architecturally executed, Condition code check pass, exception return

The counter counts each architecturally-executed exception return instruction.

Instructions defined in the following sections are counted as exception return instructions:

- For an exception return from an Exception level using AArch64, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-4-Exception-return?lang=en#beihbfcj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-4-Exception-return?lang=en#beihbfcj">Exception return</a>.
- For an exception return from an Exception level using AArch32, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-1-Exception-return-instructions?lang=en#beidcjac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-1-Exception-return-instructions?lang=en#beidcjac">Exception return instructions</a>.

It is <span class="small">IMPLEMENTATION SPECIFIC</span> whether the execution of an exception return instruction is counted if any of the following apply:

- Execution of the instruction is, itself, <span class="small">CONSTRAINED UNPREDICTABLE</span>.
- Execution of an exception return instruction that generates an exception.
- Execution of the instruction sets <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.IL and does not generate an exception return.
- Exit from Debug state.

> #### Note
>
> - Examples of when an exception return instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span> are if the instruction is executed in AArch32 state at EL0 or in System mode.
>
> - A particular consequence of this <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior is that an implementation that does not support AArch32 state at EL1 or higher does not have to count AArch32 `MOVS PC, LR`, and related instructions, as exception return instructions.

PMCEID0_EL0\[10\] reads as 1 if this event is implemented and 0 otherwise.

##### ​H3.4.2 Generating Exception Catch debug
events when FEAT_Debugv8p2 is not implemented

##### H3.4.2 Generating Exception Catch debug events when FEAT_Debugv8p2 is not implemented

When an Exception Catch debug event is generated after exception entry and halting is allowed at the target of the exception, the PE halts and enters Debug state:

- The PE halts and enters Debug state before the first instruction at the handler is executed, after the exception entry has updated the program counter, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>, and syndrome registers for the exception.

- The PE does not fetch instructions from the vector address before entering Debug state, if address translation is disabled in the translation regime at the target Exception level.

- A second unmasked asynchronous exception can be taken before the PE enters Debug state. If this second exception does not generate an Exception Catch debug event, the exception handler executed at the higher Exception level later returns to the trapped Exception level, causing the Exception Catch debug event to be generated again.

When an Exception Catch debug event is generated on exception return and halting is allowed at the target of the exception return:

- There is no prioritization between asynchronous exceptions, asynchronous debug events, and an Exception Catch debug event generated on an exception return.

- The PE halts and enters Debug state after the exception return has updated the program counter and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>, and before the execution of the first instruction at the return address is completed.

Otherwise, when the PE is executing code at a given Exception level, and the corresponding <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-27-EDECCR--External-Debug-Exception-Catch-Control-Register?lang=en#reg_ext_edeccr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-27-EDECCR--External-Debug-Exception-Catch-Control-Register?lang=en#reg_ext_edeccr">EDECCR</a> bit is 1, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether an Exception Catch debug event is generated.

Examples of this are:

- If the debugger writes to <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-27-EDECCR--External-Debug-Exception-Catch-Control-Register?lang=en#reg_ext_edeccr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-27-EDECCR--External-Debug-Exception-Catch-Control-Register?lang=en#reg_ext_edeccr">EDECCR</a> so that the current Exception level is trapped.

- If the OS restore code writes to <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babdgbbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babdgbbd">OSECCR</a> so that the current Exception level is trapped.

- If the code executing in AArch32 state changes the Exception level or Security state other than by an exception return, and the target Exception level is trapped. See <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-11-Synchronization-and-debug-exceptions/-G2-11-1-State-and-mode-changes-without-explicit-Context-Synchronization-events?lang=en#cegfcbdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-11-Synchronization-and-debug-exceptions/-G2-11-1-State-and-mode-changes-without-explicit-Context-Synchronization-events?lang=en#cegfcbdc">State and mode changes without explicit Context Synchronization events</a>.

<!-- -->

See also <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-2-Halting-the-PE-on-debug-events/-H2-2-5-Debug-state-entry-and-debug-event-prioritization?lang=en#babgehbh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-2-Halting-the-PE-on-debug-events/-H2-2-5-Debug-state-entry-and-debug-event-prioritization?lang=en#babgehbh">Debug state entry and debug event prioritization</a>.

> #### Note
>
> It is possible to generate Exception Catch debug events:
>
> - As a trap on all instruction fetches from the trapped Exception level as part of an instruction fetch.
>
> - On entry to the Exception level, as described in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-4-Detailed-Halting-Step-state-machine-behavior?lang=en#babcfiia" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-4-Detailed-Halting-Step-state-machine-behavior?lang=en#babcfiia">Detailed Halting Step state machine behavior</a>.
>
> This is similar to the implementation options allowed for Vector Catch debug events. The architecture does not require that the event is generated following an `ISB` operation executed at the Exception level.

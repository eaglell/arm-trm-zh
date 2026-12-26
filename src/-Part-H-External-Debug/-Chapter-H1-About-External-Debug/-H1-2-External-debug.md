#### ​H1.2 External debug

#### H1.2 External debug

Debug events allow an external debugger to halt the PE. The A-profile provides the following debug events:

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events?lang=en#babfcjha" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events?lang=en#babfcjha">Halting Step debug events</a>:

  - The debugger can use this resource to make the PE step through code one line at a time.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-3-Halt-Instruction-debug-event?lang=en#babebjgf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-3-Halt-Instruction-debug-event?lang=en#babebjgf">Halt Instruction debug event</a>:

  - This might occur when software executes the Halting breakpoint instruction, `HLT`.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-4-Exception-Catch-debug-event?lang=en#exception_catch_debug_event" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-4-Exception-Catch-debug-event?lang=en#exception_catch_debug_event">Exception Catch debug event</a>:

  - This can be programmed to occur on all entries to a given Exception level.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-5-External-Debug-Request-debug-event?lang=en#babgjjbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-5-External-Debug-Request-debug-event?lang=en#babgjjbd">External Debug Request debug event</a>:

  - An embedded cross-trigger can signal this debug event.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-6-OS-Unlock-Catch-debug-event?lang=en#babcchic" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-6-OS-Unlock-Catch-debug-event?lang=en#babcchic">OS Unlock Catch debug event</a>:

  - This might occur when the state of the OS Lock changes from locked to unlocked.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-7-Reset-Catch-debug-events?lang=en#babhbbeg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-7-Reset-Catch-debug-events?lang=en#babhbbeg">Reset Catch debug events</a>:

  - This might occur when the PE exits reset state.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-8-Software-Access-debug-event?lang=en#babcedie" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-8-Software-Access-debug-event?lang=en#babcedie">Software Access debug event</a>:

  - This can be programmed to occur when software tries to access the Breakpoint Value registers, the Breakpoint Control registers, the Watchpoint value registers, or the Watchpoint Control registers. It caused a trap to Debug state.

Breakpoints and watchpoints can also halt the PE.

When the PE is in Debug state:

- It stops executing instructions from the location indicated by the program counter, and is instead controlled through the external debug interface.

- The *Instruction Transfer Register,* ITR, passes instructions to the PE to execute in Debug state:

  - The ITR contains a single register, EDITR, and associated flow-control flags.

- The *Debug Communications Channel*, DCC, passes data between the PE and the debugger:

  - The DCC includes the data transfer registers, DTRRX and DTRTX, and associated flow-control flags.

  - Although the DCC is an essential part of Debug state operation, it can also be used in Non-debug state.

- The PE cannot service any interrupts in Debug state.

<a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State?lang=en#babgfbeg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State?lang=en#babgfbeg">Debug State</a> describes Debug state in more detail.

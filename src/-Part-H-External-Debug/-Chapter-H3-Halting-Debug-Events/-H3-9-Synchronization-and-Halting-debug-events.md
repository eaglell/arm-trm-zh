#### ​H3.9 Synchronization and Halting debug
events

#### H3.9 Synchronization and Halting debug events

The behavior of external debug depends on:

- Indirect reads of:

  - External debug registers.

  - System registers, including system debug registers.

  - Special-purpose registers.

- The state of the external authentication interface.

For some registers, all read and write accesses that update the register occur in program order, without any additional synchronization, but others require an explicit <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg">Context Synchronization event</a>. For more information on the synchronization of register updates, see:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-2-General-behavior-of-accesses-to-the-AArch64-System-registers?lang=en#beibiibd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-2-General-behavior-of-accesses-to-the-AArch64-System-registers?lang=en#beibiibd">Synchronization requirements for AArch64 System registers</a>.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-3-Synchronization-of-changes-to-the-external-debug-registers?lang=en#ciheghgh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-3-Synchronization-of-changes-to-the-external-debug-registers?lang=en#ciheghgh">Synchronization of changes to the external debug registers</a>.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-11-Synchronization-and-debug-exceptions/-G2-11-1-State-and-mode-changes-without-explicit-Context-Synchronization-events?lang=en#cegfcbdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-11-Synchronization-and-debug-exceptions/-G2-11-1-State-and-mode-changes-without-explicit-Context-Synchronization-events?lang=en#cegfcbdc">State and mode changes without explicit Context Synchronization events</a>.

<!-- -->

<!-- -->

Changes to the external authentication interface do not require explicit synchronization to affect External Debug Request debug events. See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-5-External-Debug-Request-debug-event/-H3-5-1-Synchronization-and-External-Debug-Request-debug-events?lang=en#beidfage" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-5-External-Debug-Request-debug-event/-H3-5-1-Synchronization-and-External-Debug-Request-debug-events?lang=en#beidfage">Synchronization and External Debug Request debug events</a>.

For changes that require explicit synchronization, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether instructions between the change and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg">Context Synchronization event</a> observe the old state or the new state.

This means that any change to these registers or the external authentication interface requires explicit synchronization by a <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg">Context Synchronization event</a> before the change takes effect. This ensures that for instructions appearing in program order after the change, the change affects the following:

- The generation and behavior of Breakpoint and Watchpoint debug events. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-12-Synchronization-and-debug-exceptions?lang=en#bcgebfeb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-12-Synchronization-and-debug-exceptions?lang=en#bcgebfeb">Synchronization and debug exceptions</a> for exceptions taken from AArch64 state, or <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-11-Synchronization-and-debug-exceptions?lang=en#g3bcgebfeb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-11-Synchronization-and-debug-exceptions?lang=en#g3bcgebfeb">Synchronization and debug exceptions</a> for exceptions taken from AArch32 state.

- The generation of all Halting debug events by instructions.

- Taking a pending Halting debug event or other asynchronous debug event. See:

  - <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-9-Synchronization-and-Halting-debug-events/-H3-9-1-Pending-Halting-debug-events?lang=en#babchiec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-9-Synchronization-and-Halting-debug-events/-H3-9-1-Pending-Halting-debug-events?lang=en#babchiec">Pending Halting debug events</a>.

  - <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-5-External-Debug-Request-debug-event/-H3-5-1-Synchronization-and-External-Debug-Request-debug-events?lang=en#beidfage" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-5-External-Debug-Request-debug-event/-H3-5-1-Synchronization-and-External-Debug-Request-debug-events?lang=en#beidfage">Synchronization and External Debug Request debug events</a>.

- The behavior of the Halting Step state machine. See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-5-Synchronization-and-the-Halting-Step-state-machine?lang=en#babeeaea" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-5-Synchronization-and-the-Halting-Step-state-machine?lang=en#babeeaea">Synchronization and the Halting Step state machine</a>.

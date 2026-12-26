#### ​D2.12 Synchronization and debug
exceptions

#### D2.12 Synchronization and debug exceptions

The behavior of debug depends on all of the following:

- The state of the external debug authentication interface.

- Indirect reads of:

  - External debug registers.

  - System registers, including system debug registers.

  - Special-purpose registers.

If a change is made to any of these, the effect of that change on debug exception generation cannot be relied on until after a <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg">Context Synchronization event</a> has occurred. Similarly, the effect of the change on the software step state machine cannot be relied on until after a <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg">Context Synchronization event</a> has occurred.

For any instructions executed between the time when the change is made and the time when the next <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg">Context Synchronization event</a> occurs, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether debug uses the state of the PE before the change, or the state of the PE after the change.

> <span class="documents-figcap"> Example D2-12 Example of synchronization and Breakpoint exception generation </span>
>
> <div>
>
> </div>
>
> 1.  Software changes <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-20-MDSCR-EL1--Monitor-Debug-System-Control-Register?lang=en#reg_aarch64_mdscr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-20-MDSCR-EL1--Monitor-Debug-System-Control-Register?lang=en#reg_aarch64_mdscr_el1">MDSCR_EL1</a>.MDE from 0 to 1.
>
> 2.  An instruction is executed, that would cause a Breakpoint exception if self-hosted debug uses the state of the PE after the change.
>
> 3.  A <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg">Context Synchronization event</a> occurs.
>
> In this case, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether the instruction generates a Breakpoint exception.

> <span class="documents-figcap"> Example D2-13 Example of synchronization and debug exceptions generation </span>
>
> <div>
>
> </div>
>
> 1.  Software unlocks the OS Lock.
>
> 2.  The PE executes some instructions.
>
> 3.  A <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg">Context Synchronization event</a> occurs.
>
> During the time when the PE is executing some instructions, step 2, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether debug exceptions other than Breakpoint Instruction exceptions can be generated.

> #### Note
>
> For more information, see:
>
> - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE/-D1-5-1-PSTATE-fields-that-are-meaningful-in-AArch64-state?lang=en#chdjhihb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE/-D1-5-1-PSTATE-fields-that-are-meaningful-in-AArch64-state?lang=en#chdjhihb">Accessing PSTATE fields</a>.
>
> - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-2-General-behavior-of-accesses-to-the-AArch64-System-registers?lang=en#beibiibd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-2-General-behavior-of-accesses-to-the-AArch64-System-registers?lang=en#beibiibd">Synchronization requirements for AArch64 System registers</a>.
>
> - <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-3-Synchronization-of-changes-to-the-external-debug-registers?lang=en#ciheghgh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-3-Synchronization-of-changes-to-the-external-debug-registers?lang=en#ciheghgh">Synchronization of changes to the external debug registers</a>.

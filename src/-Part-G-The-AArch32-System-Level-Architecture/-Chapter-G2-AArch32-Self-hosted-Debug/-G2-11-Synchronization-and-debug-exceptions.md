#### ​G2.11 Synchronization and debug
exceptions

#### G2.11 Synchronization and debug exceptions

The behavior of debug depends on all of the following:

- The state of the external debug authentication interface.

- Indirect reads of:

  - External debug registers.

  - System registers, including system debug registers.

  - Special-purpose registers.

If a change is made to any of these, the effect of that change on debug exception generation cannot be relied on until after a <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg">Context Synchronization event</a> has occurred.

For any instructions executed between the time when the change is made and the time when the next <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg">Context Synchronization event</a> occurs, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether debug uses the state of the PE before the change, or the state of the PE after the change.

> <span class="documents-figcap"> Example G2-4 Example of synchronization and Breakpoint exception generation </span>
>
> <div>
>
> </div>
>
> 1.  Software changes <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-14-DBGDSCRext--Debug-Status-and-Control-Register--External-View?lang=en#reg_aarch32_dbgdscrext" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-14-DBGDSCRext--Debug-Status-and-Control-Register--External-View?lang=en#reg_aarch32_dbgdscrext">DBGDSCRext</a>.MDBGen from 0 to 1.
>
> 2.  An instruction is executed, that would cause a Breakpoint exception if self-hosted debug uses the state of the PE after the change.
>
> 3.  A <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg">Context Synchronization event</a> occurs.
>
> In this case, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether the instruction generates a Breakpoint exception.

> <span class="documents-figcap"> Example G2-5 Example of synchronization and debug exceptions generation </span>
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
> - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-2-General-behavior-of-System-registers?lang=en#cbhjiabf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-2-General-behavior-of-System-registers?lang=en#cbhjiabf">Synchronization of changes to AArch32 System registers</a>.
>
> - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE/-G1-11-1-Accessing-PSTATE-fields?lang=en#chdfiedj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE/-G1-11-1-Accessing-PSTATE-fields?lang=en#chdfiedj">Accessing PSTATE fields</a>.
>
> - <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-3-Synchronization-of-changes-to-the-external-debug-registers?lang=en#ciheghgh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-3-Synchronization-of-changes-to-the-external-debug-registers?lang=en#ciheghgh">Synchronization of changes to the external debug registers</a>.

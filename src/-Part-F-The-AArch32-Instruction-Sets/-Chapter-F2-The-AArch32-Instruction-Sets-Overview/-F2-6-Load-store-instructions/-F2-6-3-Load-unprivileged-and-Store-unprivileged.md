##### ​F2.6.3 Load unprivileged and Store
unprivileged

##### F2.6.3 Load unprivileged and Store unprivileged

When executing at EL0, a Load unprivileged or Store unprivileged instruction operates in the same way as the corresponding ordinary load or store instruction. For example, an `LDRT` instruction executes in exactly the same way as the equivalent `LDR` instruction. When executed at PL1, Load unprivileged and Store unprivileged instructions behave as they would if they were executed at EL0. For example, an `LDRT` instruction executes in exactly the way that the equivalent `LDR` instruction would execute at EL0. In particular, the instructions make unprivileged memory accesses.

> #### Note
>
> As described in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-7-Security-state--Exception-levels--and-AArch32-execution-privilege?lang=en#chdfhajj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-7-Security-state--Exception-levels--and-AArch32-execution-privilege?lang=en#chdfhajj">Security state, Exception levels, and AArch32 execution privilege</a>, execution at PL1 describes all of the following:
>
> - Execution at Non-secure EL1 using AArch32.
>
> - Execution at Secure EL1 using AArch32 when EL3 is not implemented.
>
> - Execution at Secure EL1 using AArch32 when EL3 is implemented and is using AArch64.
>
> - Execution at Secure EL3 when EL3 is implemented and is using AArch32.

The Load unprivileged and Store unprivileged instructions are <span class="small">CONSTRAINED UNPREDICTABLE</span> if executed at EL2.

For more information about execution privilege, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-6-Memory-access-control/-G5-6-1-About-access-permissions?lang=en#chdefdbi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-6-Memory-access-control/-G5-6-1-About-access-permissions?lang=en#chdefdbi">About access permissions</a>.

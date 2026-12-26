##### ​0x0009, EXC_TAKEN, Exception
taken

##### `0x0009`, EXC_TAKEN, Exception taken

The counter counts each exception taken.

It is <span class="small">IMPLEMENTATION SPECIFIC</span> whether the counter counts each entry to Debug state.

> #### Note
>
> The counter counts the PE exceptions described in:
>
> - For exceptions taken to an Exception level using AArch64, Exception entry.
> - For exceptions taken to an Exception level using AArch32, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-17-AArch32-state-exception-descriptions?lang=en#beidfaic" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-17-AArch32-state-exception-descriptions?lang=en#beidfaic">AArch32 state exception descriptions</a>.

PMCEID0_EL0\[9\] reads as 1 if this event is implemented and 0 otherwise.

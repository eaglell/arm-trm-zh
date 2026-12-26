##### ​H3.5.1 Synchronization and External Debug
Request debug events

##### H3.5.1 Synchronization and External Debug Request debug events

For all Context synchronization events, if an External Debug Request debug event is asserted before the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg">Context Synchronization event</a>, and the External Debug Request debug event remains asserted and halting is allowed after the Context synchronization event, then the debug event is taken and the PE enters Debug state before the first instruction following the Context synchronization event completes its execution.

An External Debug Request debug event that is being asserted when the PE comes out of reset is taken, and the PE enters Debug state before the first instruction after the reset completes its execution, provided that halting is allowed when the PE exits reset state.

If the first instruction after the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg">Context Synchronization event</a> or after coming out of reset generates a synchronous exception then the architecture does not define the order in which the debug event and the exception or exceptions are taken.

Otherwise, when all of the following are true, External Debug Request debug events must be taken in finite time, without requiring the synchronization of any necessary change to the external authentication interface:

- Halting is allowed.

- The PE is not in a low-power state that is not required to exit on an external debug request. See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-3-Core-power-domain-power-states?lang=en#chdjjjee" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-3-Core-power-domain-power-states?lang=en#chdjjjee">Core power domain power states</a>.

External debug request is a wakeup event for `WFI`, `WFIT`, `WFE`, or `WFET` instructions. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state?lang=en#beicbjid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state?lang=en#beicbjid">Mechanisms for entering a low-power state</a>.

> #### Note
>
> These rules are based on the rules that apply when taking asynchronous exceptions. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#beiccadh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#beiccadh">Asynchronous exception types</a>.

If an unmasked External Debug Request debug event was pending but is changed to not pending before it is taken, then the architecture permits the External Debug Request debug event to be taken, but does not require this to happen. If the External Debug Request debug event is taken then it must be taken before the first <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg">Context Synchronization event</a> after the External Debug Request debug event was changed to not pending.

<a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-5-External-Debug-Request-debug-event/-H3-5-1-Synchronization-and-External-Debug-Request-debug-events?lang=en#ex_babejehi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-5-External-Debug-Request-debug-event/-H3-5-1-Synchronization-and-External-Debug-Request-debug-events?lang=en#ex_babejehi">Example H3-3</a> shows an example of the synchronization requirements.

> <span class="documents-figcap"> Example H3-3 Synchronization requirements </span>
>
> <div>
>
> </div>
>
> Secure software locks up in a tight loop, so it executes indefinitely without any synchronization operations. An External debug request must be able to break the PE out of that loop. This is a requirement even if **DBGEN** or **SPIDEN** or both are LOW on entry to the loop, meaning that halting is prohibited, and are only asserted HIGH later.

##### ​G1.8.1 The effect of implementing EL2 on
the Exception model

##### G1.8.1 The effect of implementing EL2 on the Exception model

An implementation that includes EL2 implements the following exceptions:

- Hypervisor Call (HVC) exception.

- Traps to EL2. <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-22-Configurable-instruction-controls/-G1-22-5-EL2-configurable-controls?lang=en#beidfafd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-22-Configurable-instruction-controls/-G1-22-5-EL2-configurable-controls?lang=en#beidfafd">EL2 configurable controls</a>, describes these.

- All of the virtual interrupts:

  - Virtual SError.

  - Virtual IRQ.

  - Virtual FIQ.

HVC exceptions are always taken to EL2. All virtual interrupts are always taken to EL1, and can only be taken from Non-secure EL1 or EL0.

Each of the virtual interrupts can be independently enabled using controls at EL2.

Each of the virtual interrupts has a corresponding physical interrupt. See <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-8-Virtualization/-G1-8-1-The-effect-of-implementing-EL2-on-the-Exception-model?lang=en#g1beibchbh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-8-Virtualization/-G1-8-1-The-effect-of-implementing-EL2-on-the-Exception-model?lang=en#g1beibchbh">Virtual interrupts</a>.

When a virtual interrupt is enabled, its corresponding physical exception is taken to EL2, unless EL3 has configured that physical exception to be taken to EL3. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-16-Asynchronous-exception-behavior-for-exceptions-taken-from-AArch32-state?lang=en#beighjbc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-16-Asynchronous-exception-behavior-for-exceptions-taken-from-AArch32-state?lang=en#beighjbc">Asynchronous exception behavior for exceptions taken from AArch32 state</a>.

An implementation that includes EL2 also:

- Provides controls that can be used to route some synchronous exceptions, taken from Non-secure state, to EL2. For more information, see:

  - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-13-Handling-exceptions-that-are-taken-to-an-Exception-level-using-AArch32/-G1-13-6-Routing-exceptions-from-Non-secure-EL0-to-EL2?lang=en#beiicdac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-13-Handling-exceptions-that-are-taken-to-an-Exception-level-using-AArch32/-G1-13-6-Routing-exceptions-from-Non-secure-EL0-to-EL2?lang=en#beiicdac">Routing exceptions from Non-secure EL0 to EL2</a>.

  - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-13-Handling-exceptions-that-are-taken-to-an-Exception-level-using-AArch32/-G1-13-7-Routing-debug-exceptions-to-EL2-using-AArch32?lang=en#beijccii" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-13-Handling-exceptions-that-are-taken-to-an-Exception-level-using-AArch32/-G1-13-7-Routing-debug-exceptions-to-EL2-using-AArch32?lang=en#beijccii">Routing debug exceptions to EL2 using AArch32</a>.

  - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-14-Routing-of-aborts-taken-to-AArch32-state?lang=en#beijfcaf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-14-Routing-of-aborts-taken-to-AArch32-state?lang=en#beijfcaf">Routing of aborts taken to AArch32 state</a>.

- Provides mechanisms to trap PE operations to EL2. See <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-22-Configurable-instruction-controls/-G1-22-5-EL2-configurable-controls?lang=en#beidfafd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-22-Configurable-instruction-controls/-G1-22-5-EL2-configurable-controls?lang=en#beidfafd">EL2 configurable controls</a>.

  When an operation is trapped to EL2, the hypervisor typically either:

  - Emulates the required operation. The application running in the Guest OS is unaware of the trap.

  - Returns an error to the Guest OS.

###### G1.8.1.1 Virtual interrupts

The virtual interrupts have names that correspond to the physical interrupts, as shown in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-8-Virtualization/-G1-8-1-The-effect-of-implementing-EL2-on-the-Exception-model?lang=en#tbl_g1beiiabdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-8-Virtualization/-G1-8-1-The-effect-of-implementing-EL2-on-the-Exception-model?lang=en#tbl_g1beiiabdc">Table G1-4</a>.

<div>

| Physical interrupt | Corresponding virtual interrupt |
|--------------------|---------------------------------|
| External SError    | Virtual SError                  |
| IRQ                | Virtual IRQ                     |
| FIQ                | Virtual FIQ                     |

Table G1-4 The virtual interrupts

</div>

Software executing at EL2 can use virtual interrupts to signal physical interrupts to Non-secure EL1 and Non-secure EL0. <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-8-Virtualization/-G1-8-1-The-effect-of-implementing-EL2-on-the-Exception-model?lang=en#ex_g1chdfhaji" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-8-Virtualization/-G1-8-1-The-effect-of-implementing-EL2-on-the-Exception-model?lang=en#ex_g1chdfhaji">Example G1-1</a> shows a usage model for virtual interrupts.

> <span class="documents-figcap"> Example G1-1 Virtual interrupt usage model </span>
>
> <div>
>
> </div>
>
> A usage model is as follows:
>
> 1.  Software executing at EL2 routes a physical interrupt to EL2.
>
> 2.  When a physical interrupt of that type occurs, the exception handler executing in EL2 determines whether the interrupt can be handled in EL2 or requires routing to a Guest OS in EL1. If the interrupt requires routing to a Guest OS:
>
>     - If the Guest OS is currently running, the hypervisor uses the appropriate virtual interrupt type to signal the physical interrupt to the Guest OS.
>
>     - If the Guest OS is not currently running, the physical interrupt is marked as pending for the Guest OS. When the hypervisor next switches to the virtual machine that is running that Guest OS, the hypervisor uses the appropriate virtual interrupt type to signal the physical interrupt to the Guest OS.

Non-secure EL1 and Non-secure EL0 modes cannot distinguish a virtual interrupt from the corresponding physical interrupt.

For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-16-Asynchronous-exception-behavior-for-exceptions-taken-from-AArch32-state/-G1-16-1-Virtual-exceptions-when-an-implementation-includes-EL2?lang=en#beiegdhd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-16-Asynchronous-exception-behavior-for-exceptions-taken-from-AArch32-state/-G1-16-1-Virtual-exceptions-when-an-implementation-includes-EL2?lang=en#beiegdhd">Virtual exceptions when an implementation includes EL2</a>.

#### ​H3.2 Halting Step debug events

#### H3.2 Halting Step debug events

Halting Step is a debug resource that a debugger can use to make the PE step through code one instruction at a time. This section describes the Halting Step debug events. It is divided into the following sections:

<div>

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-1-Overview-of-a-Halting-Step-debug-event?lang=en#babjchhc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-1-Overview-of-a-Halting-Step-debug-event?lang=en#babjchhc">Overview of a Halting Step debug event</a>

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-2-The-Halting-Step-state-machine?lang=en#babfeafb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-2-The-Halting-Step-state-machine?lang=en#babfeafb">The Halting Step state machine</a>

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-3-Using-Halting-Step?lang=en#babfijbh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-3-Using-Halting-Step?lang=en#babfijbh">Using Halting Step</a>

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-4-Detailed-Halting-Step-state-machine-behavior?lang=en#babcfiia" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-4-Detailed-Halting-Step-state-machine-behavior?lang=en#babcfiia">Detailed Halting Step state machine behavior</a>

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-5-Synchronization-and-the-Halting-Step-state-machine?lang=en#babeeaea" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-5-Synchronization-and-the-Halting-Step-state-machine?lang=en#babeeaea">Synchronization and the Halting Step state machine</a>

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-6-Stepping-T32-IT-instructions?lang=en#babjefcd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-6-Stepping-T32-IT-instructions?lang=en#babjefcd">Stepping T32 <code>IT</code> instructions</a>

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-7-Disabling-interrupts-while-stepping?lang=en#beifbidh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-7-Disabling-interrupts-while-stepping?lang=en#beifbidh">Disabling interrupts while stepping</a>

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-8-Syndrome-information-on-Halting-Step?lang=en#babejeje" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-8-Syndrome-information-on-Halting-Step?lang=en#babejeje">Syndrome information on Halting Step</a>

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-9-Pseudocode-description-of-Halting-Step-debug-events?lang=en#babibiji" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-9-Pseudocode-description-of-Halting-Step-debug-events?lang=en#babibiji">Pseudocode description of Halting Step debug events</a>

</div>

The architecture describes the behavior as a simple Halting Step state machine. See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-2-The-Halting-Step-state-machine?lang=en#babfeafb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-2-Halting-Step-debug-events/-H3-2-2-The-Halting-Step-state-machine?lang=en#babfeafb">The Halting Step state machine</a>.

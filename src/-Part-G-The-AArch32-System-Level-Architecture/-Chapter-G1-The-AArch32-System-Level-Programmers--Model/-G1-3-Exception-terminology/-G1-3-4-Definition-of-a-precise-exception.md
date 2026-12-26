##### ​G1.3.4 Definition of a precise
exception

##### G1.3.4 Definition of a precise exception

An exception is described as *precise* when the exception handler receives the PE state and memory system state that is consistent with the PE having executed all of the instructions up to but not including the point in the instruction stream where the exception was taken, and none afterwards.

An exception is described as *imprecise* if it is not precise.

Other than the SError exception all exceptions that are taken to AArch32 state are required to be precise. For each occurrence of an SError exception, whether the interrupt is precise or imprecise is <span class="small">IMPLEMENTATION DEFINED</span>.

The terms precise and imprecise can also apply to Debug state entry. See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-2-Halting-the-PE-on-debug-events/-H2-2-6-Imprecise-entry-to-Debug-state?lang=en#babgcjbb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-2-Halting-the-PE-on-debug-events/-H2-2-6-Imprecise-entry-to-Debug-state?lang=en#babgcjbb">Imprecise entry to Debug state</a>.

Where a synchronous exception that is taken to AArch32 state is generated as part of an instruction that performs more than one single-copy atomic memory access, the definition of precise permits that the values in registers or memory affected by those instructions can be <span class="small">UNKNOWN</span>, provided that:

- The accesses affecting those registers or memory locations do not, themselves, generate exceptions.

- The registers are not involved in the calculation of the memory address that is used by the instruction.

In AArch32 state, examples of instructions that perform more than one single-copy atomic memory access are the `LDM` and `STM` instructions.

> #### Note
>
> For the definition of a single-copy atomic access, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-2-Atomicity-in-the-Arm-architecture/-E2-2-2-Properties-of-single-copy-atomic-accesses?lang=en#aa32chdhgeie" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-2-Atomicity-in-the-Arm-architecture/-E2-2-2-Properties-of-single-copy-atomic-accesses?lang=en#aa32chdhgeie">Properties of single-copy atomic accesses</a>.

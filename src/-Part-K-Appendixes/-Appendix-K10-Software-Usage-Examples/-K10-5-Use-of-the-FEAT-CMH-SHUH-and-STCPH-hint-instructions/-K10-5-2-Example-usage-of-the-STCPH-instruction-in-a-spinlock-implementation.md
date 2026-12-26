##### ​K10.5.2 Example usage of the STCPH
instruction in a spinlock implementation

##### K10.5.2 Example usage of the STCPH instruction in a spinlock implementation

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_cmh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_cmh">FEAT_CMH</a> provides a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-395-STCPH?lang=en#isa_stcph" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-395-STCPH?lang=en#isa_stcph"><code>STCPH</code></a> instruction, that PE software can use to signal to the memory system that if the next instruction in program order generates an Explicit Memory Write Effect, then there is a performance benefit if that Explicit Memory Write Effect is sequenced before Memory Effects from other threads of execution in the coherence order to the same location. For atomic instructions, there is performance benefit if the corresponding Explicit Memory Read Effect is sequenced before Memory Effects from other threads of execution in the coherence order to the same location. This includes cases in which a `CAS` generates an Explicit Memory Read Effect before it is known whether the comparison will be equal.

One example use of the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-371-SHUH?lang=en#isa_shuh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-371-SHUH?lang=en#isa_shuh"><code>SHUH</code></a> instruction is in spinlocks. Spinlocks offer a simple mutual exclusion mechanism with low storage overhead. Concurrent accesses by multiple threads of execution often slow down both the acquisition of the lock as well as the release. <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-5-Use-of-the-FEAT-CMH-SHUH-and-STCPH-hint-instructions/-K10-5-2-Example-usage-of-the-STCPH-instruction-in-a-spinlock-implementation?lang=en#ex_stcph_in_spinlock_example" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-5-Use-of-the-FEAT-CMH-SHUH-and-STCPH-hint-instructions/-K10-5-2-Example-usage-of-the-STCPH-instruction-in-a-spinlock-implementation?lang=en#ex_stcph_in_spinlock_example">Example K10-7</a> is a simplified code example implementing a spinlock. Note that the critical section is abstracted out, whereas real code would have a return from the acquire function and a later call to the release function following execution of the critical section.

> <span class="documents-figcap"> Example K10-6 Simplified spinlock implementation, without STCPH </span>
>
> <div>
>
> </div>
>
>     ; Lock acquire portion
>
>             MOV      x2, #1           ; #1 indicates a taken lock
>             MOV      x1, #0           ; #0 indicates a free lock
>             B        TRY              ; initially, try lock before reading
>     SPIN:   LDAR     x1, <lock>
>             CBNZ     x1, SPIN         ; spin if lock not free
>     TRY:    CASA     x1, x2, [<lock>] ; attempt to lock, set to #1 if currently #0
>             CBNZ     x1, SPIN         ; spin if lock attempt failed
>
>     ; Critical section
>
>     ; Lock release portion
>             MOV       x1, #0
>             STLR      x1, [<lock>]

Once the lock becomes available, multiple threads may attempt to perform `CASA` on the lock concurrently. The first thread that performs `CASA` will succeed in taking the lock. Other threads may have outstanding requests in the memory system to get the line in a unique state and attempt to take the lock. These attempts may move the line away from the PE of the successful thread before it is able to release the lock. If the memory system handles these requests in the order they are received, the write that releases the lock will be delayed by all outstanding acquire attempts, even though those attempts will fail to acquire the lock. <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-5-Use-of-the-FEAT-CMH-SHUH-and-STCPH-hint-instructions/-K10-5-2-Example-usage-of-the-STCPH-instruction-in-a-spinlock-implementation?lang=en#ex_stcph_in_spinlock_example" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-5-Use-of-the-FEAT-CMH-SHUH-and-STCPH-hint-instructions/-K10-5-2-Example-usage-of-the-STCPH-instruction-in-a-spinlock-implementation?lang=en#ex_stcph_in_spinlock_example">Example K10-7</a> shows how <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-371-SHUH?lang=en#isa_shuh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-371-SHUH?lang=en#isa_shuh"><code>SHUH</code></a> may be used in the lock release portion to mitigate this ordering problem.

> <span class="documents-figcap"> Example K10-7 Spinlock implementation with STCPH </span>
>
> <div>
>
> </div>
>
>     ; lock release portion
>         MOV       x1, #0
>         STCPH
>         STLR      x1, [<lock>]

If the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-395-STCPH?lang=en#isa_stcph" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-395-STCPH?lang=en#isa_stcph"><code>STCPH</code></a> hint informs the memory system of the priority of the lock release, then the memory system can prioritize the write to the lock location by the releasing thread, ahead of outstanding transactions attempting to acquire the lock. This will enable the lock holding thread to perform the write to lock release earlier. This will also enable another thread to subsequently observe the release and acquire the lock faster.

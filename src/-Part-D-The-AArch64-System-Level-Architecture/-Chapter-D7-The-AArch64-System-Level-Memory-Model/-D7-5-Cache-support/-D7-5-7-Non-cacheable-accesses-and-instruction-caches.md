##### ​D7.5.7 Non-cacheable accesses and
instruction caches

##### D7.5.7 Non-cacheable accesses and instruction caches

In AArch64 state, instruction accesses to Write-Through or Non-cacheable Normal memory can be held in instruction caches.

Correspondingly, the sequence for ensuring that modifications to instructions are available for execution must include invalidation of the modified locations from the instruction cache, even if the instructions are held in Normal Non-cacheable memory. This includes cases where System register Cacheability control fields force instruction accesses to memory to be Non-cacheable.

Therefore when using self-modified code in Non-cacheable space in a uniprocessor system, the following sequence is required:

    ; Enter this code with <Wt> containing the new 32-bit instruction
    ; to be held at a location pointed to by <Xn> in Normal Non-cacheable memory.
    STR <Wt>, [Xn]
    DSB ISH; Ensure visibility of the data stored
    IC IVAU, [Xn] ; Invalidate instruction cache by VA to PoU
    DSB ISH; Ensure completion of the invalidations
    ISB ;

In a multiprocessor system, the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-43-IC-IVAU--Instruction-Cache-line-Invalidate-by-VA-to-PoU?lang=en#reg_aarch64_ic_ivau" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-43-IC-IVAU--Instruction-Cache-line-Invalidate-by-VA-to-PoU?lang=en#reg_aarch64_ic_ivau">IC IVAU</a> for a non-cacheable location is broadcast to all PEs within the Inner Shareable domain of the PE running this sequence. This is despite non-cacheable normal memory locations being treated as Outer Shared in other parts of the architecture.

Additional software steps might be required to synchronize the threads with other PEs. This might be necessary so that the PEs executing the modified instructions can execute an `ISB` after completing the invalidation, and to avoid issues associated with concurrent modification and execution of instruction sequences. See also <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-2-Atomicity-in-the-Arm-architecture/-B2-2-5-Concurrent-modification-and-execution-of-instructions--CMODX-?lang=en#chdhajid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-2-Atomicity-in-the-Arm-architecture/-B2-2-5-Concurrent-modification-and-execution-of-instructions--CMODX-?lang=en#chdhajid">Concurrent modification and execution of instructions</a> and <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-2-Atomicity-in-the-Arm-architecture/-E2-2-5-Concurrent-modification-and-execution-of-instructions?lang=en#aa32chdhajid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-2-Atomicity-in-the-Arm-architecture/-E2-2-5-Concurrent-modification-and-execution-of-instructions?lang=en#aa32chdhajid">Concurrent modification and execution of instructions</a>.

Larger blocks of instructions can be modified using the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-41-IC-IALLU--Instruction-Cache-Invalidate-All-to-PoU?lang=en#reg_aarch64_ic_iallu" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-41-IC-IALLU--Instruction-Cache-Invalidate-All-to-PoU?lang=en#reg_aarch64_ic_iallu">IC IALLU</a> instruction for a uniprocessor system, or an <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-42-IC-IALLUIS--Instruction-Cache-Invalidate-All-to-PoU--Inner-Shareable?lang=en#reg_aarch64_ic_ialluis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-42-IC-IALLUIS--Instruction-Cache-Invalidate-All-to-PoU--Inner-Shareable?lang=en#reg_aarch64_ic_ialluis">IC IALLUIS</a> for a multiprocessor system.

> #### Note
>
> This section applies even when the Cacheability control fields force instruction accesses to memory in AArch64 state to be Non-cacheable, as described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-5-Enabling-and-disabling-the-caching-of-memory-accesses?lang=en#beicicci" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-5-Enabling-and-disabling-the-caching-of-memory-accesses?lang=en#beicicci">Enabling and disabling the caching of memory accesses</a>.

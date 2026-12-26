##### ​E2.5.3 Implication of caches for the
application programmer

##### E2.5.3 Implication of caches for the application programmer

In normal operation, the caches are largely invisible to the application programmer. However they can become visible when there is a breakdown in the coherency of the caches. Such a breakdown can occur:

- When memory locations are updated by other agents in the system that do not use hardware management of coherency.

- When memory updates made from the application software must be made visible to other agents in the system, without the use of hardware management of coherency.

For example:

- In the absence of hardware management of coherency of DMA accesses, in a system with a DMA controller that reads memory locations that are held in the data cache of a PE, a breakdown of coherency occurs when the PE has written new data in the data cache, but the DMA controller reads the old data held in memory.

- In a Harvard cache implementation, where there are separate instruction and data caches, a breakdown of coherency occurs when new instruction data has been written into the data cache, but the instruction cache still contains the old instruction data.

###### E2.5.3.1 Data coherency issues

Software can ensure the data coherency of caches in the following ways:

- By not using the caches in situations where coherency issues can arise. This can be achieved by:

  - Using Non-cacheable or, in some cases, Write-Through Cacheable memory.

  - Not enabling caches in the system.

- By using system calls to functions using cache maintenance instructions that execute at a higher Exception level.

- By using hardware coherency mechanisms to ensure the coherency of data accesses to memory for cacheable locations by observers within the different shareability domains, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-8-Memory-types-and-attributes/-E2-8-1-Normal-memory?lang=en#aa32chdbfefd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-8-Memory-types-and-attributes/-E2-8-1-Normal-memory?lang=en#aa32chdbfefd">Non-shareable Normal memory</a> and <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-8-Memory-types-and-attributes/-E2-8-1-Normal-memory?lang=en#aa32chdgaijg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-8-Memory-types-and-attributes/-E2-8-1-Normal-memory?lang=en#aa32chdgaijg">Shareable, Inner Shareable, and Outer Shareable Normal memory</a>.

  > #### Note
  >
  > The performance of these hardware coherency mechanisms is highly <span class="small">IMPLEMENTATION SPECIFIC</span>. In some implementations the mechanism suppresses the ability to cache shareable locations. In other implementations, cache coherency hardware can hold data in caches while managing coherency between observers within the shareability domains.

###### E2.5.3.2 Synchronization and coherency issues between data and instruction accesses

How far ahead of the current point of execution instructions are fetched from is <span class="small">IMPLEMENTATION DEFINED</span>. Such prefetching can be either a fixed or a dynamically varying number of instructions, and can follow any or all possible future execution paths. For all types of memory:

- The PE might have fetched the instructions from memory at any time since the last <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg">Context Synchronization event</a> on that PE.

- Any instructions fetched in this way might be executed multiple times, if this is required by the execution of the program, without being re-fetched from memory.

The Arm architecture does not require the hardware to ensure coherency between instruction caches and memory, even for locations of shared memory.

If software requires coherency between instruction execution and memory, it must manage this coherency using <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdjfhg">Context Synchronization events</a> and cache maintenance instructions. These can be accessed only from an Exception level that is higher than EL0, and therefore require a system call, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-9-Exception-generating-and-exception-handling-instructions?lang=en#chdfbhgh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-9-Exception-generating-and-exception-handling-instructions?lang=en#chdfbhgh">Exception-generating and exception-handling instructions</a>. The following code sequence can be used for this purpose:

    ; Coherency example for data and instruction accesses within the same Inner Shareable domain.
    ; Enter this code with <Rt> containing a new 32-bit instruction,
    ; to be held in Cacheable space at a location pointed to by Rn. Use STRH in the first line
    ; instead of STR for a 16-bit instruction.
            STR Rt, [Rn]    
            DCCMVAU Rn           ; Clean data cache by MVA to point of unification (PoU)
            DSB                  ; Ensure visibility of the data cleaned from cache
            ICIMVAU Rn           ; Invalidate instruction cache by MVA to PoU
            BPIMVA  Rn           ; Invalidate branch predictor by MVA to PoU
            DSB                  ; Ensure completion of the invalidations
            ISB                  ; Synchronize the fetched instruction stream

A write has been made coherent with an instruction fetch of a shareability domain when:

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-37-CTR--Cache-Type-Register?lang=en#reg_aarch32_ctr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-37-CTR--Cache-Type-Register?lang=en#reg_aarch32_ctr">CTR</a>.{DIC, IDC} == {0, 0}  
The location written to has been cleaned to the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babjcbhb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babjcbhb">Point of unification (PoU)</a> from the data cache, and that clean is complete for the shareability domain. Subsequently the location has been invalidated to the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babjcbhb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babjcbhb">Point of unification (PoU)</a> from the instruction cache, and that invalidation is complete for the shareability domain.

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-37-CTR--Cache-Type-Register?lang=en#reg_aarch32_ctr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-37-CTR--Cache-Type-Register?lang=en#reg_aarch32_ctr">CTR</a>.{DIC, IDC} == {0, 1}  
The write is complete for the shareability domain. Subsequently the location has been invalidated to the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babjcbhb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babjcbhb">Point of unification (PoU)</a> from the instruction cache, and that invalidation is complete for the shareability domain.

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-37-CTR--Cache-Type-Register?lang=en#reg_aarch32_ctr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-37-CTR--Cache-Type-Register?lang=en#reg_aarch32_ctr">CTR</a>.{DIC, IDC} == {1, 1}  
The write is complete for the shareability domain.

> #### Note
>
> - For accesses that are Non-cacheable or Write-Through, the clean data cache instruction is not required. For accesses that are Non-cacheable, the invalidate instruction cache is not required, because in AArch32 state these accesses are not permitted to be held in an instruction cache.
>
> - This code can be used when the thread of execution modifying the code is the same thread of execution that is executing the code. The architecture limits the set of instructions that can be executed by one thread of execution as they are being modified by another thread of execution without requiring explicit synchronization. See <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-2-Atomicity-in-the-Arm-architecture/-E2-2-5-Concurrent-modification-and-execution-of-instructions?lang=en#aa32chdhajid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-2-Atomicity-in-the-Arm-architecture/-E2-2-5-Concurrent-modification-and-execution-of-instructions?lang=en#aa32chdhajid">Concurrent modification and execution of instructions</a>.

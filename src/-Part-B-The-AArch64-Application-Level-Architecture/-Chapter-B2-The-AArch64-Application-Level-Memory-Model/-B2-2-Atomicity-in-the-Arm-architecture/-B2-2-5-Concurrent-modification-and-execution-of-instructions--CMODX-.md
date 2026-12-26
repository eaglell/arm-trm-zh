##### ​B2.2.5 Concurrent modification and
execution of instructions (CMODX)

##### B2.2.5 Concurrent modification and execution of instructions (CMODX)

The Arm architecture limits the set of instructions that can be executed by one thread of execution as they are being modified by another thread of execution without requiring explicit synchronization.

Concurrent modification and execution of instructions can lead to the resulting instruction behaving like any possible sequence of instructions executable at the same Exception level. However, the behavior is more restricted if both the instruction before and the instruction after modification are one of `ADR`, `ADRP`, `B`, `B.cond`, `BL`, `BRK`, `CB<cc>`, `CBB<cc>`, `CBH<cc>`, `CBNZ`, `CBZ`, `HVC`, `ISB`, `MOVK`, `MOVN`, `MOVZ`, `NOP`, `SMC`, `SVC`, `TBNZ`, `TBZ`, `TRCIT`, or `UDF`.

The more restricted behavior is that the architecture guarantees that the behavior of the instruction that is being concurrently modified and executed is consistent with execution of either:

- The instruction originally fetched.

- A fetch of the modified instruction.

When the cases of the more restricted behavior do not apply, to avoid <span class="small">UNPREDICTABLE</span> or <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, instruction modifications must be explicitly synchronized before they are executed. The required synchronization is as follows:

1.  No PE must be executing an instruction when another PE is modifying that instruction.

2.  To ensure that the modified instructions are observable, a PE that is writing the instructions must issue the following sequence of instructions and operations:

        ; Coherency example for data and instruction accesses within the same Inner Shareable domain.
        ; enter this code with <Wt> containing a new 32-bit instruction,
        ; to be held in Cacheable space at a location pointed to by Xn.
                STR Wt, [Xn]
                DC CVAU, Xn                 ; Clean data cache by VA to point of unification (PoU)
                DSB ISH                     ; Ensure visibility of the data cleaned from cache
                IC IVAU, Xn                 ; Invalidate instruction cache by VA to PoU
                DSB ISH

    > #### Note
    >
    > - The `DC CVAU` operation is not required if the area of memory is either Non-cacheable or Write-Through Cacheable.
    >
    > - If the contents of physical memory differ between the mappings, changing the mapping of VAs to PAs can cause the instructions to be concurrently modified by one PE and executed by another PE. If the modifications affect instructions other than those listed as being acceptable for modification, synchronization must be used to avoid <span class="small">UNPREDICTABLE</span> or <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior.
    >
    > - In a multiprocessor system, the DC CVAU and IC IVAU are broadcast to all PEs within the Inner Shareable domain of the PE running this sequence.

3.  When the modified instructions are observable, each PE that is executing the modified instructions must execute an `ISB` or perform a context synchronization event to ensure execution of the modified instructions:

                 ISB                              ; Synchronize fetched instruction stream

> #### Note
>
> For the purposes of CMODX behavior, it is not considered a modification of an instruction at a Location L if a Memory Write Effect E<sub>2</sub> writes the same value to L that was written by the latest Memory Write Effect E<sub>1</sub> earlier in the coherence order for L than E<sub>2</sub>.

For more information about the required synchronization operation, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-7-Caches-and-memory-hierarchy/-B2-7-4-Implication-of-caches-for-the-application-programmer?lang=en#chdjdajf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-7-Caches-and-memory-hierarchy/-B2-7-4-Implication-of-caches-for-the-application-programmer?lang=en#chdjdajf">Synchronization and coherency issues between data and instruction accesses</a>.

For information about memory accesses caused by instruction fetches, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-7-Ordering-relations?lang=en#beijgcdf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-7-Ordering-relations?lang=en#beijgcdf">Ordering relations</a>.

##### ​G5.10.2 Instruction caches

##### G5.10.2 Instruction caches

In the Arm architecture, an instruction cache is a cache that is accessed only as a result of an instruction fetch. Therefore, an instruction cache is never written to by any load or store instruction executed by the PE.

The Arm architecture permits different behaviors for instruction caches. These are identified by descriptions of the associated expected implementation. The following subsections describe the behavior associated with these cache types, including any occasions where explicit cache maintenance is required to make the use of memory address translation transparent to the instruction cache:

<div>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-10-Caches-in-VMSAv8-32/-G5-10-2-Instruction-caches?lang=en#beifbagb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-10-Caches-in-VMSAv8-32/-G5-10-2-Instruction-caches?lang=en#beifbagb">Physically-indexed, physically-tagged instruction caches</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-10-Caches-in-VMSAv8-32/-G5-10-2-Instruction-caches?lang=en#beieibha" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-10-Caches-in-VMSAv8-32/-G5-10-2-Instruction-caches?lang=en#beieibha">Virtually-indexed, physically-tagged instruction caches</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-10-Caches-in-VMSAv8-32/-G5-10-2-Instruction-caches?lang=en#beifdcif" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-10-Caches-in-VMSAv8-32/-G5-10-2-Instruction-caches?lang=en#beifdcif">The IVIPT architecture Extension</a>

</div>

In AArch32 state, the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-37-CTR--Cache-Type-Register?lang=en#reg_aarch32_ctr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-37-CTR--Cache-Type-Register?lang=en#reg_aarch32_ctr">CTR</a>.L1Ip field identifies the form of the instruction caches.

> #### Note
>
> For software to be portable between implementations that might use any of PIPT instruction caches or VIPT instruction caches, software must invalidate the instruction cache whenever any condition occurs that would require instruction cache maintenance for at least one of the instruction cache types.

###### G5.10.2.1 Physically-indexed, physically-tagged instruction caches

For a *Physically-indexed, physically-tagged* (PIPT) instruction cache:

- The use of memory address translation is entirely transparent to all instruction fetches other than as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-9-Mismatched-memory-attributes?lang=en#cegddhaj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-9-Mismatched-memory-attributes?lang=en#cegddhaj">Mismatched memory attributes</a>.

- If cache maintenance is performed on a memory location, the effect of that cache maintenance is visible to all aliases of that physical memory location.

An implementation that provides PIPT instruction caches implements the IVIPT Extension, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-10-Caches-in-VMSAv8-32/-G5-10-2-Instruction-caches?lang=en#beifdcif" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-10-Caches-in-VMSAv8-32/-G5-10-2-Instruction-caches?lang=en#beifdcif">The IVIPT architecture Extension</a>.

###### G5.10.2.2 Virtually-indexed, physically-tagged instruction caches

For a *Virtually-indexed, physically-tagged* (VIPT) instruction cache:

- The use of memory address translation is transparent to all instruction fetches other than for the effect of memory address translation on instruction cache invalidate by address operations or as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-9-Mismatched-memory-attributes?lang=en#cegddhaj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-9-Mismatched-memory-attributes?lang=en#cegddhaj">Mismatched memory attributes</a>.

  > #### Note
  >
  > Cache invalidation is the only cache maintenance instruction that can be performed on an instruction cache.

- If instruction cache invalidation by address is performed on a memory location, the effect of that invalidation is visible only to the VA supplied with the operation. The effect of the invalidation might not be visible to any other VA aliases of that physical memory location.

The only architecturally-guaranteed way to invalidate all aliases of a PA from a VIPT instruction cache is to invalidate the entire instruction cache.

An implementation that provides VIPT instruction caches implements the IVIPT Extension, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-10-Caches-in-VMSAv8-32/-G5-10-2-Instruction-caches?lang=en#beifdcif" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-10-Caches-in-VMSAv8-32/-G5-10-2-Instruction-caches?lang=en#beifdcif">The IVIPT architecture Extension</a>.

###### G5.10.2.3 The IVIPT architecture Extension

Any permitted instruction cache implementation can be described as implementing the *IVIPT Extension* to the Arm architecture.

The formal definition of the Arm IVIPT Extension is that it reduces the instruction cache maintenance requirement to the following condition:

- Instruction cache maintenance is required only after writing new data to a PA that holds an instruction.

> #### Note
>
> Previous versions of the Arm architecture have permitted an instruction cache option that does not implement the Arm IVIPT Extension.

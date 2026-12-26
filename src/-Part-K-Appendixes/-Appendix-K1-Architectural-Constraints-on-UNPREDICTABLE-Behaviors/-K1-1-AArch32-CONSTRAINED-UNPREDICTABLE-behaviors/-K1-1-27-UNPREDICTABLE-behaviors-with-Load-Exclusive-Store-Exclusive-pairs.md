##### ​K1.1.27 UNPREDICTABLE
behaviors with Load-Exclusive/Store-Exclusive pairs

##### K1.1.27 <span class="small">UNPREDICTABLE</span> behaviors with Load-Exclusive/Store-Exclusive pairs

<a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-10-Synchronization-and-semaphores/-E2-10-5-Load-Exclusive-and-Store-Exclusive-instruction-usage-restrictions?lang=en#cegfgdbg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-10-Synchronization-and-semaphores/-E2-10-5-Load-Exclusive-and-Store-Exclusive-instruction-usage-restrictions?lang=en#cegfgdbg">Load-Exclusive and Store-Exclusive instruction usage restrictions</a> defines a Load-Exclusive/Store-Exclusive pair, and identifies various <span class="small">CONSTRAINED UNPREDICTABLE</span> behaviors associated with using Load-Exclusive/Store-Exclusive pairs. These cases were <span class="small">UNPREDICTABLE</span> in Armv7. In summary, these cases are:

- The target virtual address of a `StoreExcl` instruction is different from the virtual address of the preceding `LoadExcl` instruction in the same thread of execution.

- The transaction size of a `StoreExcl` instruction is different from the transaction size of the preceding `LoadExcl` instruction in the same thread of execution.

- The memory attributes for a `StoreExcl` instruction are different from the memory attributes for the preceding `LoadExcl` instruction in the same thread of execution, either:

  - Because the translation of the accessed address changes between the `LoadExcl` instruction and the `StoreExcl` instruction.

  - Because the `LoadExcl` instruction and the `StoreExcl` instruction use different virtual addresses, with different attributes, that point to the same physical address.

In addition, the effect of a data or unified cache invalidate, clean, or clean and invalidate instruction on a local or global Exclusives monitor that is in the Exclusive Access state is <span class="small">CONSTRAINED UNPREDICTABLE</span>.

See the descriptions in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-10-Synchronization-and-semaphores/-E2-10-5-Load-Exclusive-and-Store-Exclusive-instruction-usage-restrictions?lang=en#cegfgdbg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-10-Synchronization-and-semaphores/-E2-10-5-Load-Exclusive-and-Store-Exclusive-instruction-usage-restrictions?lang=en#cegfgdbg">Load-Exclusive and Store-Exclusive instruction usage restrictions</a> for the permitted behavior in each of these cases, and any constraints that might apply to whether the case is <span class="small">CONSTRAINED UNPREDICTABLE</span>.

> #### Note
>
> Additional <span class="small">CONSTRAINED UNPREDICTABLE</span> cases can apply to Load-Exclusive and Store-Exclusive instructions, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-30-CONSTRAINED-UNPREDICTABLE-behavior-for-T32-and-A32-System-instructions-in-the-base-instruction-set?lang=en#ceghhaha" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-30-CONSTRAINED-UNPREDICTABLE-behavior-for-T32-and-A32-System-instructions-in-the-base-instruction-set?lang=en#ceghhaha"><span class="small">CONSTRAINED UNPREDICTABLE</span> behavior for T32 and A32 System instructions in the base instruction set</a>.

##### ​K1.2.15 CONSTRAINED
UNPREDICTABLE behaviors with SVE memory accesses

##### K1.2.15 <span class="small">CONSTRAINED UNPREDICTABLE</span> behaviors with SVE memory accesses

The <span class="small">CONSTRAINED UNPREDICTABLE</span> behaviors that are associated with memory accesses due to loads and stores also apply to SVE vector load and store instructions. The <span class="small">CONSTRAINED UNPREDICTABLE</span> behaviors are described in <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-13-Crossing-a-page-boundary-with-different-memory-types-or-Shareability-attributes?lang=en#cegccgae" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-13-Crossing-a-page-boundary-with-different-memory-types-or-Shareability-attributes?lang=en#cegccgae">Crossing a page boundary with different memory types or Shareability attributes</a> and <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-14-Crossing-a-peripheral-boundary-with-a-Device-access?lang=en#cegjiecj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-14-Crossing-a-peripheral-boundary-with-a-Device-access?lang=en#cegjiecj">Crossing a peripheral boundary with a Device access</a>.

The <span class="small">CONSTRAINED UNPREDICTABLE</span> behaviors apply to the following SVE memory accesses:

- When an SVE unpredicated contiguous load or store instruction accesses an address range that crosses a boundary between memory types, Shareability attributes, or peripherals.

- When an SVE predicated contiguous load or store instruction performs memory accesses that are associated with Active elements on both sides of a boundary between different memory types, Shareability attributes, or peripherals.

- When an SVE predicated non-contiguous load or store instruction performs a memory access that is associated with an Active element that crosses a boundary between memory types, Shareability attributes, or peripherals.

Memory addresses that are associated with *Inactive elements* cannot trigger <span class="small">CONSTRAINED UNPREDICTABLE</span> behaviors.

If SVE vector loads and stores trigger a <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior that then generates an alignment fault, the fault is handled in the same as any other synchronous memory fault caused by an SVE load or store instruction.

See also <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-5-Synchronous-exception-types?lang=en#ngftj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-5-Synchronous-exception-types?lang=en#ngftj">R<sub>NGFTJ</sub></a>.

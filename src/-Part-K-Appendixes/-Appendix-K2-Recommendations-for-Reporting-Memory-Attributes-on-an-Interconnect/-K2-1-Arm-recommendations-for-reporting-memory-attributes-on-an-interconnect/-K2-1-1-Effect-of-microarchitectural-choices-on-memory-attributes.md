##### ​K2.1.1 Effect of microarchitectural choices
on memory attributes

##### K2.1.1 Effect of microarchitectural choices on memory attributes

Implementations of the Arm architecture permit considerable variability in the presentation of memory attributes on the interconnect fabric, particularly in cases where the PE implementation does not provide optimized support for a memory type. For example, an implementation might treat Write-Through locations as Non-cacheable at some level of cache, because functionally this is consistent with the definition of Write-Through, but for the particular implementation the performance trade-off does not merit the hardware directly providing Write-Through capability. However, in such implementations, the assigned memory attributes are not changed by the microarchitectural choices. The microarchitecture simply implements different ways of handling some memory attributes.

Therefore, Arm strongly recommended that where any or all of the following memory attributes are presented on the interface between a PE and an interconnect fabric, the attributes that are presented are completely consistent with the attributes defined by the translation system:

- The memory type, Normal or Device.

- The Early Write Acknowledgment attribute.

- The ordering requirements.

- The Shareability.

- The Cacheability, including where practicable, the allocation hints.

###### K2.1.1.1 Effect when memory accesses are forced to be Non-cacheable

Arm also strongly recommends that the effects of forcing accesses to Normal memory to be Non-cacheable, as described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-5-Enabling-and-disabling-the-caching-of-memory-accesses?lang=en#beicicci" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-5-Enabling-and-disabling-the-caching-of-memory-accesses?lang=en#beicicci">Enabling and disabling the caching of memory accesses</a> for AArch64 and in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-4-AArch32-cache-and-branch-predictor-support/-G4-4-4-Enabling-and-disabling-the-caching-of-memory-accesses-in-AArch32-state?lang=en#beicjjfj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-4-AArch32-cache-and-branch-predictor-support/-G4-4-4-Enabling-and-disabling-the-caching-of-memory-accesses-in-AArch32-state?lang=en#beicjjfj">Enabling and disabling the caching of memory accesses in AArch32 state</a> for AArch32, are reflected on the interconnect by the memory type and attributes used for memory transactions generated while the cache is disabled.

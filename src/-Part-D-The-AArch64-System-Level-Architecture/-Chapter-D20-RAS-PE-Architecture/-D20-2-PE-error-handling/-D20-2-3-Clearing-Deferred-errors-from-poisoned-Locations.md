##### ​D20.2.3 Clearing Deferred errors from
poisoned Locations

##### D20.2.3 Clearing Deferred errors from poisoned Locations

###### D20.2.3.1 Poison-atomicity of Memory Write Effects

<div class="documents-inline-definition-list">

D <sub>YQQLJ</sub>  
<div id="yqqlj">

A Memory Write Effect is *poison-atomic* if the Memory Write Effect removes a <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_deferred_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_deferred_error">Deferred error</a> (<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_poisoned" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_poisoned">poison</a>) at all Locations written to by the Memory Write Effect.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XVFDG</sub>  
<div id="xvfdg">

For each store instruction with Explicit Memory Write Effects, it is <span class="small">IMPLEMENTATION DEFINED</span> whether the Memory Write Effects are poison-atomic for a region of physical memory. This includes the `DC ZVA` and/or `DC GZVA` instructions.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QSBKL</sub>  
<div id="qsbkl">

If a Location in a region of physical memory supports the poison-atomic property for a store instruction, then all Locations in the same naturally-aligned region support this for the same store instruction, where the size of the region is the largest translation granule that the PE supports.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CSJLP</sub>  
<div id="csjlp">

Support for the poison-atomic property for a store instruction is a property of both the PE as well as the system. That is, if the system includes a PE that supports the poison-atomic property for the instruction, then both the PE and the system support this instruction such that it is guaranteed to be poison-atomic.

For example, the system should not split cache line writes of data to be smaller than the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_poison_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_poison_granule">poison granule</a> of the downstream component in order to preserve poison-atomicity of a `DC {G}ZVA` instruction.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZRSSM</sub>  
<div id="zrssm">

There is no architected means to discover the poison-atomic property for `DC ZVA` or `DC GZVA` for any region of physical memory.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NXNTY</sub>  
<div id="nxnty">

When a Memory Write Effect to a Location is not poison-atomic, the Memory Write Effect propagates a <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_deferred_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_deferred_error">Deferred error</a> previously at the Location to the new value being written.

> <span class="documents-figcap"> Example D20-8 </span>
>
> <div>
>
> </div>
>
> A region of physical memory uses Error Correction Codes (ECC) to provide error detection and correction. The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_protection_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_protection_granule">protection granule</a> for this region of memory is the size of a range covered by a single ECC. The ECC is also used to encode a <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_poisoned" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_poisoned">poison</a> value. This means the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_poison_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_poison_granule">poison granule</a> is the same size as the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_protection_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_protection_granule">protection granule</a>, for this region of physical memory.
>
> A write that is smaller than the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_protection_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_protection_granule">protection granule</a> to this region of physical memory must read the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_protection_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_protection_granule">protection granule</a> containing the Location being written in order to calculate a new ECC for the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_protection_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_protection_granule">protection granule</a>. If the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_protection_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_protection_granule">protection granule</a> contains <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_poisoned" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_poisoned">poison</a>, then a <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_poisoned" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_poisoned">poisoned</a> value is written back, meaning the write is not poison-atomic.
>
> If a write overwrites the entire <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_protection_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_protection_granule">protection granule</a>, then the system can calculate a new ECC for the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_protection_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_protection_granule">protection granule</a> without reading the previous contents, meaning the write can be poison-atomic.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GLFCV</sub>  
<div id="glfcv">

A system might require software to stop using the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_protection_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_protection_granule">protection granule</a> until the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_deferred_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_deferred_error">Deferred error</a> can be removed.

For example, by not using the physical page containing the granule until the system is reset. The architecture does not set any limit on the size of a <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_protection_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_protection_granule">protection granule</a>, and it might be larger than a translation granule.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HPJFJ</sub>  
<div id="hpjfj">

The size of the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_poison_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_poison_granule">poison granule</a> is <span class="small">IMPLEMENTATION DEFINED</span> and might vary from moment to moment, instruction to instruction, and by Location. The size of the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_poison_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_poison_granule">poison granule</a> might be the same as the size of the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_protection_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_protection_granule">protection granule</a>, but this is not guaranteed. See also <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-2-PE-error-handling/-D20-2-1-PE-error-detection?lang=en#wltpv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-2-PE-error-handling/-D20-2-1-PE-error-detection?lang=en#wltpv">R<sub>WLTPV</sub></a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CBCMK</sub>  
<div id="cbcmk">

The regions of physical memory that support the poison-atomic property are <span class="small">IMPLEMENTATION DEFINED</span>. Systems might have multiple physical memory types, including multiple physical memory regions used for bulk memory.

</div>

</div>

###### D20.2.3.2 Removing poison

<div class="documents-inline-definition-list">

I <sub>VZRKL</sub>  
<div id="vzrkl">

For guidance on mechanisms that software can use to remove <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_poisoned" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_poisoned">poison</a> from a Location, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-8-Use-of-the-RAS-Extension?lang=en#mdsec_use_of_the_ras_extension" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-8-Use-of-the-RAS-Extension?lang=en#mdsec_use_of_the_ras_extension">Use of the RAS Extension</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PSLGW</sub>  
<div id="pslgw">

In order to test that <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_poisoned" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_poisoned">poison</a> has been removed from a Location, after the Location has been overwritten by a known-good value, software must be able to read back the Location from physical memory to check that the <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_poisoned" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_poisoned">poison</a> has been removed and the error is not persistent.

To do this, software must ensure that the Location has been cleaned and invalidated from all caches, so that the read returns a value from the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-8-About-cache-maintenance-in-AArch64-state?lang=en#mdterm_point_of_physical_storage" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-8-About-cache-maintenance-in-AArch64-state?lang=en#mdterm_point_of_physical_storage">Point of Physical Storage</a> for the Location, and not any intermediate cache.

The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-8-About-cache-maintenance-in-AArch64-state?lang=en#beifcdgi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-8-About-cache-maintenance-in-AArch64-state?lang=en#beifcdgi">Point of Coherency</a> might be before a transparent unified cache, meaning that it might be before the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-8-About-cache-maintenance-in-AArch64-state?lang=en#mdterm_point_of_physical_storage" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-8-About-cache-maintenance-in-AArch64-state?lang=en#mdterm_point_of_physical_storage">Point of Physical Storage</a> for a Location.

For more information on the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-8-About-cache-maintenance-in-AArch64-state?lang=en#mdterm_point_of_physical_storage" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-8-About-cache-maintenance-in-AArch64-state?lang=en#mdterm_point_of_physical_storage">Point of Physical Storage</a>, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-9-A64-Cache-maintenance-instructions?lang=en#chdbfich" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-9-A64-Cache-maintenance-instructions?lang=en#chdbfich">A64 Cache maintenance instructions</a>.

</div>

</div>

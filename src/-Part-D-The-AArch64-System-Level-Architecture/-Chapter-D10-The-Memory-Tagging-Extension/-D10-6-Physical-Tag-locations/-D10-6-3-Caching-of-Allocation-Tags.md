##### ​D10.6.3
Caching of Allocation Tags

##### D10.6.3 Caching of Allocation Tags

<div class="documents-inline-definition-list">

R <sub>PMQPF</sub>  
<div id="pmqpf">

When data is evicted from a cache entry at a cache level, the evicted data can overwrite data in memory that has been written by another observer if either, or any of the following are true:

- The data has been written by an Observer in the Shareability domain of that memory location, where the maximum size of the memory that can be overwritten is defined by the Cache Write-Back Granule in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.

- The associated *Allocation Tags* have been written to by an Observer in the Shareability domain of that memory location, where the maximum size of the memory that can be overwritten is defined by the Cache Write-Back Granule in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SCMLX</sub>  
<div id="scmlx">

In an implementation where data evicted from a cache entry can overwrite data written by another observer due to the associated *Allocation Tags* in that cache having being written, a cache maintenance operation that cleans data must also clean the associated *Allocation Tags*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XPPBK</sub>  
<div id="xppbk">

If *Allocation Tag storage* is accessible at a data memory location, when *Allocation Tags* are evicted from a cache entry at a cache level, the evicted *Allocation Tags* can overwrite *Allocation Tags* in memory that have been written by another observer if the *Allocation Tags* associated with memory within an address range of the size of the Cache Write-Back Granule, and are aligned to that size, have been written by an observer in the Shareability domain of that memory location.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FYDLC</sub>  
<div id="fydlc">

If an implementation can overwrite *Allocation Tags* in memory that have been written by another Observer, where the *Allocation Tags* have not been written by an Observer in the Shareability domain of that memory location, then a cache maintenance operation which:

- Cleans data from a cache level must also clean the associated *Allocation Tags*.

- Invalidates, or cleans and invalidates data from a cache level, must also clean and invalidate the associated *Allocation Tags*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CKJYV</sub>  
<div id="ckjyv">

If a memory region is *Untagged*, a data cache invalidation operation that would invalidate *Allocation Tags* in that memory region cleans and invalidates the *Allocation Tags*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VNMBR</sub>  
<div id="vnmbr">

For more information, see:

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh">Ordering requirements defined by the formal concurrency model</a>.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance?lang=en#aarch64_operations_cache_maintenance" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance?lang=en#aarch64_operations_cache_maintenance">A64 System instructions for cache maintenance</a>.

</div>

</div>

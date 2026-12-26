##### ​D7.5.4
Cacheable MEC transactions

##### D7.5.4 Cacheable MEC transactions

<div class="documents-inline-definition-list">

R <sub>KLLJD</sub>  
<div id="klljd">

All statements in this section and subsections require implementation of <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_mec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_mec">FEAT_MEC</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NWLXR</sub>  
<div id="nwlxr">

Each cache level is permitted to independently implement the behaviors described in this section.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NMSQG</sub>  
<div id="nmsqg">

Any memory location that has a Normal Cacheable attribute can be allocated into a cache, associated with the MECID of the translation that provided the Normal Cacheable attribute.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FKNTM</sub>  
<div id="fkntm">

In situations where Normal Non-cacheable memory is permitted to be cached in an instruction cache, it is associated with the MECID of the translation that provided the Non-cacheable attribute.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RDDXP</sub>  
<div id="rddxp">

Speculative allocation of Normal memory only occurs from the current Exception level or a higher Exception level.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MVGSH</sub>  
<div id="mvgsh">

If a Normal memory location is allocated to a cache entry due to a write access or a cache writeback, then the cache entry is associated with the MECID of that write access.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KZCZX</sub>  
<div id="kzczx">

If a cache entry for a Normal memory location is updated due to a write access or a cache writeback, then it is optional to associate the cache entry with the MECID of that write access. If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gdi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gdi">FEAT_RME_GDI</a> is implemented, and the PA space is System Agent (SA) or Non-secure Protected (NSP), then the MECID value is updated on a write access or a cache writeback.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PJNMC</sub>  
<div id="pjnmc">

If a write access targets a location that is cached and associated with a different MECID, and the write access is smaller than the Cache writeback granule, then:

- If the PA space is not SA or NSP, one of the following <span class="small">CONSTRAINED UNPREDICTABLE</span> behaviors occur:

  - The write access succeeds, the location contents become <span class="small">UNKNOWN</span>, and the MECID value associated with the cache entry is updated.

  - The write access succeeds as though the MECID values did not mismatch, and it is <span class="small">OPTIONAL</span> whether the MECID value associated with the cache entry is updated.

  - The write access succeeds, the written location contents are updated, the unwritten locations within the Cache writeback granule become <span class="small">UNKNOWN</span>, and the MECID value associated with the cache entry is updated.

- If the PA space is SA or NSP, then the write access succeeds, the written location contents are updated, the unwritten locations within the Cache writeback granule become <span class="small">UNKNOWN</span>, and the MECID value associated with the cache entry is updated.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VXMVW</sub>  
<div id="vxmvw">

If a read access, including a data read, instruction fetch, or a translation table lookup, targets a location that is cached and associated with a different MECID, then:

- If the PA space is not SA or NSP, one of the following <span class="small">CONSTRAINED UNPREDICTABLE</span> behaviors occur:

  - The data returned by the read access is <span class="small">UNKNOWN</span>.

  - The read access succeeds as though the MECID values did not mismatch.

- If the PA space is SA or NSP, then the data returned by the read access is <span class="small">UNKNOWN</span>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HJXYJ</sub>  
<div id="hjxyj">

Arm recommends that the value of all ones is used for the <span class="small">UNKNOWN</span> data, in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-4-Cacheable-MEC-transactions?lang=en#pjnmc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-4-Cacheable-MEC-transactions?lang=en#pjnmc">R<sub>PJNMC</sub></a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-4-Cacheable-MEC-transactions?lang=en#vxmvw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-4-Cacheable-MEC-transactions?lang=en#vxmvw">R<sub>VXMVW</sub></a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MWGQN</sub>  
<div id="mwgqn">

FEAT_RME_GDI promotes MEC to a primary security mechanism across contexts within the NSP and SA PA spaces. <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-4-Cacheable-MEC-transactions?lang=en#kzczx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-4-Cacheable-MEC-transactions?lang=en#kzczx">R<sub>KZCZX</sub></a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-4-Cacheable-MEC-transactions?lang=en#pjnmc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-4-Cacheable-MEC-transactions?lang=en#pjnmc">R<sub>PJNMC</sub></a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-4-Cacheable-MEC-transactions?lang=en#vxmvw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-4-Cacheable-MEC-transactions?lang=en#vxmvw">R<sub>VXMVW</sub></a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-4-Cacheable-MEC-transactions?lang=en#hjxyj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-4-Cacheable-MEC-transactions?lang=en#hjxyj">I<sub>HJXYJ</sub></a> are designed to prevent plain text data leakages in caches, across contexts. They do not prevent data corruption across contexts.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NTHZN</sub>  
<div id="nthzn">

A MECID mismatch that results in <span class="small">UNKNOWN</span> data does not cause a plaintext data leak between MECIDs.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TYGBH</sub>  
<div id="tygbh">

If a cache detects a MECID mismatch, then it is permitted to record the PA and mismatched MECIDs and generate an <span class="small">IMPLEMENTATION DEFINED</span> interrupt.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BSTPQ</sub>  
<div id="bstpq">

Associating Normal Cacheable memory accesses with a MECID is required whether or not the target location is encrypted.

</div>

</div>

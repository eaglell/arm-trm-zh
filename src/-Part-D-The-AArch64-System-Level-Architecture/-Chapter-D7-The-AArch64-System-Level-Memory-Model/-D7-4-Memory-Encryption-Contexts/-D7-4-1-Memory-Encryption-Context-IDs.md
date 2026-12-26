##### ​D7.4.1 Memory Encryption Context
IDs

##### D7.4.1 Memory Encryption Context IDs

<div class="documents-inline-definition-list">

I <sub>NCBSV</sub>  
<div id="ncbsv">

A *Memory Encryption Context ID* (MECID) is used to associate a memory access with a MEC.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TMSCH</sub>  
<div id="tmsch">

The associated MEC is based on the current Security state, Exception level, and translation configuration.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DWCZM</sub>  
<div id="dwczm">

A MEC is uniquely identified by the tuple of PA space and MECID.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PNKQV</sub>  
<div id="pnkqv">

All memory accesses, in addition to PA space and PA, are associated with a MECID.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LGNTZ</sub>  
<div id="lgntz">

Memory accesses associated with a MECID include reads, speculative reads, writes, atomics, instruction fetches and translation table lookups.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZSBJB</sub>  
<div id="zsbjb">

Each PA space has a default MECID, defined as MECID of zero.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GHVCX</sub>  
<div id="ghvcx">

For PA spaces that support memory encryption, memory accesses associated with the default MECID of zero are encrypted.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JQXXL</sub>  
<div id="jqxxl">

The Non-secure, Secure, and Root PA address spaces each support only one MEC.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RWTKJ</sub>  
<div id="rwtkj">

Accesses to the Non-secure, Secure, and Root PA spaces are associated with a default MECID of zero.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TPDCN</sub>  
<div id="tpdcn">

The Realm PA space supports multiple MECs.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RMWYN</sub>  
<div id="rmwyn">

Accesses to the Realm PA space can be associated with multiple MECIDs.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MWFGC</sub>  
<div id="mwfgc">

For accesses to Realm PA space, a MECID value of 0 is equivalent to the default MECID of zero.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KZJFJ</sub>  
<div id="kzjfj">

Each MECID is bound to a cryptographic context for encrypted memory locations. A single MECID can be bound to different cryptographic contexts for different resources. For example, multiple memory banks can have dedicated encryption engines with independent keys.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XJZYD</sub>  
<div id="xjzyd">

A MECID value is not a system-global identifier and it must be qualified by a PA space.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TRNQY</sub>  
<div id="trnqy">

If and how a device interprets the MECID associated with a register read or write is <span class="small">IMPLEMENTATION DEFINED</span>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MXBDR</sub>  
<div id="mxbdr">

Devices are not anticipated to be MECID aware.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WVTBQ</sub>  
<div id="wvtbq">

The MECIDs are configured in System registers for each supported execution context and translation regime.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VVJGP</sub>  
<div id="vvjgp">

Software is permitted to manage MECID allocation independently from VMID and ASID allocation.

</div>

</div>

###### D7.4.1.1 MECID width

<div class="documents-inline-definition-list">

R <sub>WVFDT</sub>  
<div id="wvfdt">

The MECID width is 1 to 16 bits.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RBXBC</sub>  
<div id="rbxbc">

For a PE, the supported MECID has an <span class="small">IMPLEMENTATION DEFINED</span> bit width specified by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-131-MECIDR-EL2--MEC-Identification-Register?lang=en#reg_aarch64_mecidr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-131-MECIDR-EL2--MEC-Identification-Register?lang=en#reg_aarch64_mecidr_el2">MECIDR_EL2</a>.MECIDWidthm1.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QDYKJ</sub>  
<div id="qdykj">

System components may be integrated that support MECIDs of different widths. The *common MECID width* is the smallest supported MECID width for the entire system.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BKQHQ</sub>  
<div id="bkqhq">

If the common MECID width is less than the value reported by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-131-MECIDR-EL2--MEC-Identification-Register?lang=en#reg_aarch64_mecidr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-131-MECIDR-EL2--MEC-Identification-Register?lang=en#reg_aarch64_mecidr_el2">MECIDR_EL2</a>.MECIDWidthm1, then software should pad the upper bits with zeros.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HGBXB</sub>  
<div id="hgbxb">

Because the MECID width has a finite size, MECIDs are expected to be used and re-used during the lifetime of a running system.

</div>

</div>

###### D7.4.1.2 MECID mismatch

<div class="documents-inline-definition-list">

I <sub>QBBQC</sub>  
<div id="qbbqc">

If the MECID associated with a memory access to a location is different than the MECID associated with a copy of the location in a cache, then a MECID mismatch occurs within that cache. A MECID mismatch can occur as the result of any memory access, including explicit read accesses, explicit write accesses, speculative read accesses, instruction fetches, and translation table lookups.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YDGXJ</sub>  
<div id="ydgxj">

MECID mismatches are caused by software mis-configurations, such as:

- Multiple translation table mappings to a PA with different associated MECID values.

- Insufficient cache maintenance operations when re-assigning MECID values to a granule.

- Insufficient TLB maintenance and barriers when updating MECID registers, or MEC configuration.

- Using a common MECID width that is too large for the system.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GWPRT</sub>  
<div id="gwprt">

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-131-MECIDR-EL2--MEC-Identification-Register?lang=en#reg_aarch64_mecidr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-131-MECIDR-EL2--MEC-Identification-Register?lang=en#reg_aarch64_mecidr_el2">MECIDR_EL2</a>.MECIDWidthm1 is wider than the common MECID width, then all of the following can occur:

- The memory system exhibits the behaviors due to a MECID mismatch.

- Aliased sets of MECIDs result in non-uniquely-encrypted memory.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BLZTF</sub>  
<div id="blztf">

Memory accesses with a MECID mismatch can cause either or both data corruption and data leakage across contexts.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BVDCG</sub>  
<div id="bvdcg">

Recovery from a MECID mismatch requires software to correct the configuration state and perform a clean and invalidate to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-8-About-cache-maintenance-in-AArch64-state?lang=en#chdcfefeb7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-8-About-cache-maintenance-in-AArch64-state?lang=en#chdcfefeb7">PoE</a> for all memory that might have been exposed to the MECID mismatch.

</div>

</div>

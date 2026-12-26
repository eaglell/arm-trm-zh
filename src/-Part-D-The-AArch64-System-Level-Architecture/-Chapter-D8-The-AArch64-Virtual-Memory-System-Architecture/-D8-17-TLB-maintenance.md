#### ​D8.17
TLB maintenance

#### D8.17 TLB maintenance

<div class="documents-inline-definition-list">

R <sub>RVJDB</sub>  
<div id="rvjdb">

For the purpose of TLB maintenance, a TLB entry is any structure that holds a translation table entry, including intermediate TLB caching structures and temporary working registers in translation table walk hardware.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NDFND</sub>  
<div id="ndfnd">

When a translation table walk occurs, translation table entries that are permitted to be cached in a TLB might be held in TLB caching structures.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NWYRD</sub>  
<div id="nwyrd">

Entries held in a TLB are distinguished by *translation context*. The *translation context* is all of the following context information:

- The Security state.

- The translation regime, with the exception that hardware is not required to distinguish between EL2 and EL2&0 TLB entries.

- If applicable to the translation regime, then the VMID.

- If applicable to the translation regime, then whether the translation is global or non-global.

- If the translation is non-global, then the ASID.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FFWJK</sub>  
<div id="ffwjk">

TLBs, or TLB caching structures, are not guaranteed to remain coherent with changes to translation table entries, and are therefore distinct from data caches.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZYZYK</sub>  
<div id="zyzyk">

Indexing an intermediate TLB structure by the IA is permitted.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BKKRB</sub>  
<div id="bkkrb">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_ntlbpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_ntlbpa">FEAT_nTLBPA</a> is not implemented, then indexing an intermediate TLB structure by all of the following is also permitted:

- The PA of the location holding the translation table entry.

- For stage 1 translations, the IPA of the location holding the translation table entry.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TJQVP</sub>  
<div id="tjqvp">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_ntlbpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_ntlbpa">FEAT_nTLBPA</a> is not implemented, any TLB maintenance instruction that applies to a PE with the context information that is relevant to the translation table entry ensures cached copies of translation table entries are invalidated for that PE in all of the following implementations of intermediate TLB structures:

- Indexing the TLB using the PA of the location holding the translation table entry.

- For stage 1 translations, indexing the TLB using the IPA of the location holding the translation table entry.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PFNFJ</sub>  
<div id="pfnfj">

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_ntlbpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_ntlbpa">FEAT_nTLBPA</a> permits software to determine the existence of intermediate TLB caching structures that are indexed by PA or IPA and perform TLB maintenance accordingly when it would otherwise not be required.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LGSCG</sub>  
<div id="lgscg">

When a TLB maintenance instruction targets only stage 1 entries, all of the following apply:

- The maintenance applies to any entries in caching structures that include stage 1 information used to translate the address or range of addresses being invalidated.

- If the TLB maintenance targets a specific ASID, then entries in caching structures that are not tagged with the specific ASID are not invalidated.

- If the stage 1 translation information contained in a single Block or Page has been collectively cached as one or more smaller TLB entries, for example as the result of splintering, then all entries containing that stage 1 information are invalidated, regardless of whether the entry would be used to translate the address being invalidated.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TVTYQ</sub>  
<div id="tvtyq">

When a TLB maintenance instruction applies only to stage 2 entries, all of the following apply:

- The maintenance applies to any entries in caching structures that include only stage 2 information used to translate the address or range of addresses being invalidated.

- If the stage 2 translation information contained in a single Block or Page has been collectively cached as one or more smaller TLB entries, for example as the result of splintering, then all entries containing that stage 2 information are invalidated, regardless of whether the entry would be used to translate the address being invalidated.

- The maintenance is not required to apply to structures combining stage 1 and stage 2 information used to translate the address or range of addresses being invalidated.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GNJPZ</sub>  
<div id="gnjpz">

When a TLB maintenance instruction applies to both stage 1 and stage 2 entries, all of the following apply:

- The maintenance applies to any entries in caching structures that include stage 1 information.

- The maintenance applies to any entries in caching structures that include stage 2 information.

- The maintenance applies to structures combining stage 1 and stage 2 information.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PVVPF</sub>  
<div id="pvvpf">

TLB maintenance instructions that remove dirty state from stage 2 entries apply to entries that meet all of the following requirements:

- The entry would be used for stage 2 translation. This applies if the TLB entry holds information from stage 2 translation only, or combined information from stage 1 and stage 2 translation.

- The entry would be used with the current <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-16-Translation-Lookaside-Buffers/-D8-16-3-Use-of-ASIDs-and-VMIDs-to-reduce-TLB-maintenance-requirements?lang=en#chdhaiiai3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-16-Translation-Lookaside-Buffers/-D8-16-3-Use-of-ASIDs-and-VMIDs-to-reduce-TLB-maintenance-requirements?lang=en#chdhaiiai3">VMID</a>.

- The entry would be used in an EL1&0 translation regime in the Security state selected by the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.{NSE, NS}.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SYCZJ</sub>  
<div id="syczj">

If the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.{NSE, NS} is {0, 0} and the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.EEL2 is 0, then no TLB entries are affected by TLB maintenance instructions that only remove dirty state from stage 2 entries.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NNZGV</sub>  
<div id="nnzgv">

When a TLB maintenance instruction applies only to remove dirty state from stage 2 entries, in a manner consistent with clearing the S2AP\[1\] bit, or the Dirty bit if Indirect permissions are used, all of the following apply:

- If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.HD is 1 and the TLB entry was a cached copy of a writable-dirty descriptor, then a subsequent Memory Write Effect whose address is translated by that TLB entry causes hardware to update the stage 2 dirty state, including checking to ensure that the cached copy of the descriptor is not stale with regard to the descriptor in memory.

- If Direct permissions are used at stage 2, and the TLB entry was a cached copy of a descriptor that allowed write permission and had DBM = 0, then a subsequent Memory Write Effect whose address is translated by that TLB entry causes a check to ensure that the cached copy of the descriptor is not stale with regard to the descriptor in memory.

- If Indirect or Direct permissions are used at stage 2, but <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.HD is 0, then it is permitted for a subsequent Memory Write Effect whose address is translated by that TLB entry to generate a stage 2 Permission fault.

- In all cases, over-invalidation is permitted, and it is possible that a subsequent Memory Write Effect whose address is causes a new translation table walk.

These requirements apply for all Memory Write Effects whose address is, including both explicit writes and implicit writes, such as writes that are part of a hardware update of a stage 1 translation table entry.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SWNLK</sub>  
<div id="swnlk">

TLB maintenance operations that only remove dirty state from stage 2 entries apply regardless of the stage 2 Overlay permissions. Only the Base permissions in the TLB entries determine the effect of these TLBI operations.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GPPYH</sub>  
<div id="gppyh">

When a translation table entry associated with a specific VMID or ASID is modified, software is required to invalidate the corresponding TLB entry to ensure that the modified translation table entry is visible to subsequent execution, including speculative execution.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VNRFW</sub>  
<div id="vnrfw">

When a System register field is modified and that field is permitted to be cached in a TLB, software is required to invalidate all TLB entries that might be affected by the field, at any address translation stage in the translation regime even if the translation stage is disabled, using the appropriate VMID and ASID, after any required System register synchronization.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-2-General-behavior-of-accesses-to-the-AArch64-System-registers?lang=en#beibiibd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-2-General-behavior-of-accesses-to-the-AArch64-System-registers?lang=en#beibiibd">Synchronization requirements for AArch64 System registers</a> and <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-3-CONSTRAINED-UNPREDICTABLE-behaviors-due-to-caching-of-control-or-data-values?lang=en#ceghbjbh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-3-CONSTRAINED-UNPREDICTABLE-behaviors-due-to-caching-of-control-or-data-values?lang=en#ceghbjbh"><span class="small">CONSTRAINED UNPREDICTABLE</span> behaviors due to caching of control or data values</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WZCBG</sub>  
<div id="wzcbg">

When a translation table entry that generates a Translation fault, Address size fault, or Access flag fault is changed to one that does not fault, all of the following apply to software:

- TLB invalidation is not required because an entry that generates one of the listed faults is never cached in a TLB.

- A Context synchronization event is required to ensure that the completed change to the translation table entry affects subsequent instruction fetches.

</div>

</div>

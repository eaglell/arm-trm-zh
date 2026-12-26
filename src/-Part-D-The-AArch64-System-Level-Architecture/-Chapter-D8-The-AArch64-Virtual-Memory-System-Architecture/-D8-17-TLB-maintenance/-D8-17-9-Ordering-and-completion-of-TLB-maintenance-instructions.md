##### ​D8.17.9 Ordering and completion of TLB
maintenance instructions

##### D8.17.9 Ordering and completion of TLB maintenance instructions

<div class="documents-inline-definition-list">

I <sub>LRZPL</sub>  
<div id="lrzpl">

The ordering rules between TLBI Effects and Memory Effects, DC Effects and IC Effects have been formalized and appear in section <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh">Ordering requirements defined by the formal concurrency model</a>. The information here is not intended to contradict that section.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TGVWD</sub>  
<div id="tgvwd">

For all of the following instructions, the effects of a TLB maintenance instruction can be observed in any order relative to that instruction unless a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb"><code>DSB</code></a> is executed between the instructions:

- Any load or store instruction.

- Another TLB maintenance instruction.

- A data or instruction cache maintenance instruction.

For more information, see the definitions <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-7-Ordering-relations?lang=en#dsb_ordered_before" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-7-Ordering-relations?lang=en#dsb_ordered_before">DSB-ordered-before</a> and <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-8-Observation-relations?lang=en#tlbi_coherence_before" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-8-Observation-relations?lang=en#tlbi_coherence_before">TLBI-coherence-before</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QRNJC</sub>  
<div id="qrnjc">

A TLB maintenance instruction executed by a PE causes a TLB maintenance operation to occur on each PE within the Shareability domain specified by the instruction and System register configuration.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SQTCY</sub>  
<div id="sqtcy">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_tlbid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_tlbid">FEAT_TLBID</a> is implemented, the set of PEs affected by a TLB maintenance instruction can be reduced to PEs that are also within the TLBI Domain specified by the instruction and System register configuration.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance/-D8-17-1-TLBI-Domains?lang=en#mdsec_tlbi_domains" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance/-D8-17-1-TLBI-Domains?lang=en#mdsec_tlbi_domains">TLBI Domains</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NVLMG</sub>  
<div id="nvlmg">

If a TLB maintenance instruction has the nXS qualifier, then the associated TLB maintenance operations have the nXS qualifier.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SFCHD</sub>  
<div id="sfchd">

If a TLB maintenance instruction does not have the nXS qualifier and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.FnXS is 1, then all of the following apply:

- When the instruction is not executed at EL1, the associated TLB maintenance operations do not have the nXS qualifier.

- When the instruction is executed at EL1, the associated TLB maintenance operations have the nXS qualifier.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BBMSB</sub>  
<div id="bbmsb">

If a translation regime uses two translation stages, then the XS attribute used to determine the behavior of a TLB maintenance instruction with the nXS qualifier is the attribute determined after both translation stages have been applied.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WWQZZ</sub>  
<div id="wwqzz">

When a TLB maintenance instruction is executed, *in-scope old translation information* is any translation information related to addresses within the scope of that instruction that is not consistent with one or more of the following:

- The architectural translation information held in the translation tables.

- Any architecture translation information that is Coherence-after the information held in the translation tables.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YMDMJ</sub>  
<div id="ymdmj">

In-scope old translation information might be held in TLBs or other non-coherent caching structures.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DRRWJ</sub>  
<div id="drrwj">

For a PE that handles a TLB maintenance operation, an Effect E<sub>1</sub> generated by an instruction I<sub>1</sub> executed by that PE is required to complete before the TLB maintenance operation has finished if all of the following apply:

- One of the following applies:

  - The TLB maintenance operation does not have the nXS qualifier.

  - The TLB maintenance operation has the nXS qualifier and the translation that corresponds to E<sub>1</sub> has the XS attribute set to 0.

- The translation that corresponds to E<sub>2</sub> uses the in-scope old translation.

- E<sub>1</sub> appears in program order before E<sub>2</sub>.

- E<sub>1</sub> is Locally-ordered-before E<sub>2</sub>.

<!-- -->

For more information, see the definition <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-7-Ordering-relations?lang=en#tlbi_ordered_before" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-7-Ordering-relations?lang=en#tlbi_ordered_before">TLBI-ordered-before</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>STPSQ</sub>  
<div id="stpsq">

For a PE that handles a TLB maintenance operation without the nXS qualifier, the TLB maintenance operation is finished when all Memory Effects, DC Effects and IC Effects by that PE using in-scope old translation information are complete.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TSJSN</sub>  
<div id="tsjsn">

For a PE that handles a TLB maintenance operation with the nXS qualifier, the TLB maintenance operation is finished when all Memory Effects, DC Effects and IC Effects by that PE using in-scope old translation information with the XS attribute set to 0 are complete.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KFTWB</sub>  
<div id="kftwb">

For best real-time performance, Arm recommends that the completion of a TLB maintenance instruction with the nXS qualifier executed by a PE should not depend on the completion of any memory accesses with the XS attribute set to 1 generated by a second PE.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TFQRW</sub>  
<div id="tfqrw">

To guarantee completion of memory accesses with the XS attribute set to 1, software must use a TLBI maintenance instruction without the nXS qualifier, and a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb"><code>DSB</code></a> without the nXS qualifier.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DCJQM</sub>  
<div id="dcjqm">

When the TLB maintenance operations specified by a TLB maintenance instruction are finished for all PEs, the TLB maintenance instruction is complete.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LXHLD</sub>  
<div id="lxhld">

If a TLB maintenance instruction is complete, then no new memory accesses using the in-scope old translation information are architecturally performed by any observer that is affected by the TLB maintenance instruction.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CPZSM</sub>  
<div id="cpzsm">

If it is impossible for software running on any observer to determine that the memory accesses have been performed, then speculative memory accesses can be performed using in-scope old translation information.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GYXJX</sub>  
<div id="gyxjx">

A <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb"><code>DSB</code></a> instruction can be used to ensure the completion of TLB maintenance instructions. For more information, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-9-Data-Synchronization-Barrier?lang=en#beicefjh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-9-Data-Synchronization-Barrier?lang=en#beicefjh">Data Synchronization Barrier</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YNJCP</sub>  
<div id="ynjcp">

When a PE, PEx, executes a TLB maintenance instruction, the instruction can complete at any time after it is issued, but the instruction is only guaranteed to be finished for a PE other than PEx after the execution of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb"><code>DSB</code></a> by the PEx.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BLDZX</sub>  
<div id="bldzx">

For the TLB of a PE that issues a TLB maintenance instruction, one of the following determines when the instruction is guaranteed to be complete:

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_ets2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_ets2">FEAT_ETS2</a> is not implemented, then the instruction is guaranteed to be complete after the execution of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb"><code>DSB</code></a> by that PE, followed by a Context synchronization event.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_ets2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_ets2">FEAT_ETS2</a> is implemented, all of the following determine when the instruction is guaranteed to be complete:

  - If the instruction applies only to translations without execute permission and where translation information that is coherence-after also do not have execute permission, then the instruction is guaranteed to be complete after the execution of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb"><code>DSB</code></a> by that PE.

  - If the instruction applies to any translations with execute permission, then the instruction is guaranteed to be complete after the execution of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb"><code>DSB</code></a> by that PE, followed by a Context synchronization event.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MGRRK</sub>  
<div id="mgrrk">

For more information, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh">Ordering requirements defined by the formal concurrency model</a>.

</div>

</div>

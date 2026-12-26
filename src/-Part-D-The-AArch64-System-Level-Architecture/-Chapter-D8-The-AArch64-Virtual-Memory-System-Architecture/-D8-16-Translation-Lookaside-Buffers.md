#### ​D8.16 Translation Lookaside Buffers

#### D8.16 Translation Lookaside Buffers

<div class="documents-inline-definition-list">

I <sub>ZVNKM</sub>  
<div id="zvnkm">

The Arm architecture does not specify any structure of *Translation Lookaside Buffers* (TLBs), and permits any structure that complies with the requirements described in this section.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XCLRD</sub>  
<div id="xclrd">

Translation table entries that generate a Translation fault, an Address size fault, or an Access flag fault are never cached in a TLB.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SQBCS</sub>  
<div id="sqbcs">

If a stage of translation is enabled for a translation regime that is not out-of-context, any translation table entry for that stage that does not cause a Translation fault, an Address size fault, or an Access flag fault is permitted to be cached in a TLB or intermediate TLB caching structure as the result of an explicit or speculative access.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZVMQM</sub>  
<div id="zvmqm">

A translation table entry is not permitted to be cached in a TLB or intermediate caching structure if a synchronous external abort on the translation table walk prevents the PE from determining if the translation table entry would otherwise cause a Translation fault, an Address size fault, or an Access flag fault.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RCGCH</sub>  
<div id="rcgch">

When address translation is enabled, if a translation table entry meets all of the following requirements, then that translation table entry is permitted to be cached in a TLB or intermediate TLB caching structure at any time:

- The translation table entry itself does not generate a Translation fault, an Address size fault, or an Access flag fault.

- The translation table entry is not from a translation regime configured by an Exception level that is lower than the current Exception level.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LBGNR</sub>  
<div id="lbgnr">

The Arm architecture permits TLBs to cache certain information from System control registers, including when any or all translation stages are disabled. The individual register descriptions specify System control register fields are permitted to be cached in a TLB.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions?lang=en#autogen_registers_aarch64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions?lang=en#autogen_registers_aarch64">AArch64 System Register Descriptions</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JBNTF</sub>  
<div id="jbntf">

For any System register field that is described as being permitted to be cached in a TLB, if that field takes an <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> as a result of a System register control field at a higher Exception level, then the Effective value is also permitted to be cached in a TLB.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RLTGW</sub>  
<div id="rltgw">

The VMSA provides TLB maintenance instructions for the management of TLB contents.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NDCMB</sub>  
<div id="ndcmb">

When a translation stage is disabled and then re-enabled, TLB entries are not corrupted.

</div>

</div>

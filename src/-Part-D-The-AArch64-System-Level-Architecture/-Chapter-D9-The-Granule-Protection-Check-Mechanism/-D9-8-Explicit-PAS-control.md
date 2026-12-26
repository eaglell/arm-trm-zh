#### ​D9.8
Explicit PAS control

#### D9.8 Explicit PAS control

<div class="documents-inline-definition-list">

I <sub>HHZGR</sub>  
<div id="hhzgr">

The <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-18-APAS?lang=en#isa_apas_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-18-APAS?lang=en#isa_apas_sys"><code>APAS</code></a> instruction provides an architected mechanism for directly programming the PA space association for regions of memory that support memory-side dynamic PA space association. For example, this might be needed for memory expansion devices that maintain a local association between PA and PA space at cache-line granularity.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LGVKV</sub>  
<div id="lgvkv">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gpc3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gpc3">FEAT_RME_GPC3</a> is implemented, then an <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-18-APAS?lang=en#isa_apas_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-18-APAS?lang=en#isa_apas_sys"><code>APAS</code></a> `Xt` instruction is defined, which can be used to set the PA space of specific memory locations that are sensitive to the instruction.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XDGGD</sub>  
<div id="xdggd">

It is <span class="small">IMPLEMENTATION DEFINED</span> which regions of memory support the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-18-APAS?lang=en#isa_apas_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-18-APAS?lang=en#isa_apas_sys"><code>APAS</code></a> instruction. For regions that support the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-18-APAS?lang=en#isa_apas_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-18-APAS?lang=en#isa_apas_sys"><code>APAS</code></a> instruction, the following are also <span class="small">IMPLEMENTATION DEFINED</span>:

- The supported PA spaces.

- The meaning of the Target Attributes field when it is nonzero.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BGQNC</sub>  
<div id="bgqnc">

The granularity that an <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-18-APAS?lang=en#isa_apas_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-18-APAS?lang=en#isa_apas_sys"><code>APAS</code></a> instruction applies to is an <span class="small">IMPLEMENTATION DEFINED</span> naturally-aligned value that is at least 64 bytes.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DQJHQ</sub>  
<div id="dqjhq">

If the Target Attributes field is nonzero then the instruction might indicate a granularity larger than 64B.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CDCDK</sub>  
<div id="cdcdk">

Arm expects that if <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-18-APAS?lang=en#isa_apas_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-18-APAS?lang=en#isa_apas_sys"><code>APAS</code></a> is issued to a location that does not support the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-18-APAS?lang=en#isa_apas_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-18-APAS?lang=en#isa_apas_sys"><code>APAS</code></a> instruction, or to a location that cannot be associated with the indicated PA space, then the instruction has no effect on the location and does not generate an External abort.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JYZRN</sub>  
<div id="jyzrn">

An <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-18-APAS?lang=en#isa_apas_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-18-APAS?lang=en#isa_apas_sys"><code>APAS</code></a> instruction is permitted, but not required, to change the contents of the affected locations.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JHVFK</sub>  
<div id="jhvfk">

An <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-18-APAS?lang=en#isa_apas_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-18-APAS?lang=en#isa_apas_sys"><code>APAS</code></a> instruction has the same ordering behavior as VA-based cache maintenance instructions issued to the Outer Shareable shareability domain. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-9-A64-Cache-maintenance-instructions?lang=en#chdieehg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-9-A64-Cache-maintenance-instructions?lang=en#chdieehg">Ordering and completion of data and instruction cache instructions</a> for more information. This includes aspects relating to the minimum size of cache lines, indicated by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.DminLine.

Completion of a `DSB SY` guarantees that the effects of an <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-18-APAS?lang=en#isa_apas_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-18-APAS?lang=en#isa_apas_sys"><code>APAS</code></a> instruction are observable by all observers inside and outside of the Outer Shareable shareability domain.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VQTWW</sub>  
<div id="vqtww">

The <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-18-APAS?lang=en#isa_apas_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-18-APAS?lang=en#isa_apas_sys"><code>APAS</code></a> instruction is <span class="small">UNDEFINED</span> at EL2 and below.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NZVRX</sub>  
<div id="nzvrx">

The <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-18-APAS?lang=en#isa_apas_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-18-APAS?lang=en#isa_apas_sys"><code>APAS</code></a> instruction is not subject to granule protection checks.

</div>

</div>

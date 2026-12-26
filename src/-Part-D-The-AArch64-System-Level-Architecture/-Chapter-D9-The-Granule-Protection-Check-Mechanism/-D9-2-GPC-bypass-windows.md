#### ​D9.2
GPC bypass windows

#### D9.2 GPC bypass windows

<div class="documents-inline-definition-list">

R <sub>ZNCFP</sub>  
<div id="zncfp">

All statements in this section require implementation of <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gpc3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gpc3">FEAT_RME_GPC3</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JJLRM</sub>  
<div id="jjlrm">

*Granule Protection Table* (GPT) lookups can be skipped in portions of the memory map by using *GPC bypass windows*. All GPC bypass windows are the same size and have a base address that is aligned to a common stride value.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XJPJF</sub>  
<div id="xjpjf">

The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-54-GPCBW-EL3--Granule-Protection-Check-Bypass-Window-Register--EL3-?lang=en#reg_aarch64_gpcbw_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-54-GPCBW-EL3--Granule-Protection-Check-Bypass-Window-Register--EL3-?lang=en#reg_aarch64_gpcbw_el3">GPCBW_EL3</a> System register describes the base, size, and stride properties of the GPC bypass windows. The following diagram illustrates how GPC bypass windows are described using <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-54-GPCBW-EL3--Granule-Protection-Check-Bypass-Window-Register--EL3-?lang=en#reg_aarch64_gpcbw_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-54-GPCBW-EL3--Granule-Protection-Check-Bypass-Window-Register--EL3-?lang=en#reg_aarch64_gpcbw_el3">GPCBW_EL3</a> fields.

<div id="fig_gpc_bypass_window" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D9-1 GPC bypass windows</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89eb2?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89eb2" alt="GPC bypass windows" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SRQWF</sub>  
<div id="srqwf">

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.GPCBW is set to 1 and a PA falls within a GPC bypass window range, then the GPC behaves as if the GPI encoding for the PA is *All accesses permitted*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VKXCB</sub>  
<div id="vkxcb">

GPC bypass windows are always located within the protected PA space that is configured using <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.PPS.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XNHTX</sub>  
<div id="xnhtx">

The GPC bypass window check does not modify the GPC fault reporting priority shown in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D9-The-Granule-Protection-Check-Mechanism/-D9-4-GPC-faults?lang=en#tbl_mdtbl_gpc_fault_priority" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D9-The-Granule-Protection-Check-Mechanism/-D9-4-GPC-faults?lang=en#tbl_mdtbl_gpc_fault_priority">Table D9-2</a>, and is performed immediately after priority 3, *Granule protection fault at Level 0*.

</div>

</div>

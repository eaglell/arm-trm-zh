##### ​D24.2.143
NVHCR_EL2, Nested Virtual Hypervisor Configuration
Register

##### D24.2.143 NVHCR_EL2, Nested Virtual Hypervisor Configuration Register

The NVHCR_EL2 characteristics are:

Purpose  
Provides storage for a virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a> under nested virtualization. Except for the TGE bit, all bits in this register are simply stateful and have no effect on PE behavior.

<!-- -->

Configuration  
This register is present only when FEAT_NV3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to NVHCR_EL2 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
NVHCR_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_nvhcr_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8acfb?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8acfb" />

</div>

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_twedel">TWEDEL, bits \[63:60\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_twedel_twedel">When FEAT_TWED is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TWEDEL under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TWEDEL == `'1'`.

<span id="field_aarch64_nvhcr_el2_fieldset_0_twedel_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_tweden">TWEDEn, bit \[59\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_tweden_tweden">When FEAT_TWED is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TWEDEn under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TWEDEn == `'1'`.

<span id="field_aarch64_nvhcr_el2_fieldset_0_tweden_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_tid5">TID5, bit \[58\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_tid5_tid5">When FEAT_MTE2 is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TID5 under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TID5 == `'1'`.

<span id="field_aarch64_nvhcr_el2_fieldset_0_tid5_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_dct">DCT, bit \[57\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_dct_dct">When FEAT_MTE2 is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.DCT under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.DCT == `'1'`.

<span id="field_aarch64_nvhcr_el2_fieldset_0_dct_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_ata">ATA, bit \[56\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_ata_ata">When FEAT_MTE2 is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.ATA under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.ATA == `'1'`.

<span id="field_aarch64_nvhcr_el2_fieldset_0_ata_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_ttlbos">TTLBOS, bit \[55\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_ttlbos_ttlbos">When FEAT_EVT is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TTLBOS under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TTLBOS == `'1'`.

<span id="field_aarch64_nvhcr_el2_fieldset_0_ttlbos_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_ttlbis">TTLBIS, bit \[54\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_ttlbis_ttlbis">When FEAT_EVT is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TTLBIS under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TTLBIS == `'1'`.

<span id="field_aarch64_nvhcr_el2_fieldset_0_ttlbis_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_enscxt">EnSCXT, bit \[53\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_enscxt_enscxt">When FEAT_CSV2_2 is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.EnSCXT under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.EnSCXT == `'1'`.

<span id="field_aarch64_nvhcr_el2_fieldset_0_enscxt_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_tocu">TOCU, bit \[52\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_tocu_tocu">When FEAT_EVT is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TOCU under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TOCU == `'1'`.

<span id="field_aarch64_nvhcr_el2_fieldset_0_tocu_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_amvoffen">AMVOFFEN, bit \[51\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_amvoffen_amvoffen">When FEAT_AMUv1p1 is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.AMVOFFEN under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.AMVOFFEN == `'1'`.

<span id="field_aarch64_nvhcr_el2_fieldset_0_amvoffen_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_ticab">TICAB, bit \[50\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_ticab_ticab">When FEAT_EVT is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TICAB under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TICAB == `'1'`.

<span id="field_aarch64_nvhcr_el2_fieldset_0_ticab_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_tid4">TID4, bit \[49\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_tid4_tid4">When FEAT_EVT is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TID4 under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TID4 == `'1'`.

<span id="field_aarch64_nvhcr_el2_fieldset_0_tid4_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_gpf">GPF, bit \[48\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_gpf_gpf">When FEAT_RME is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.GPF under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.GPF == `'1'`.

<span id="field_aarch64_nvhcr_el2_fieldset_0_gpf_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_fien">FIEN, bit \[47\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_fien_fien">When FEAT_RASv1p1 is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.FIEN under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.FIEN == `'1'`.

<span id="field_aarch64_nvhcr_el2_fieldset_0_fien_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_fwb">FWB, bit \[46\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_fwb_fwb">When FEAT_S2FWB is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.FWB under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.FWB == `'1'`.

<span id="field_aarch64_nvhcr_el2_fieldset_0_fwb_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_nv2">NV2, bit \[45\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_nv2_nv2">When FEAT_NV2 is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.NV2 under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.NV2 == `'1'`.

<span id="field_aarch64_nvhcr_el2_fieldset_0_nv2_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_at">AT, bit \[44\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_at_at">When FEAT_NV is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.AT under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.AT == `'1'`.

<span id="field_aarch64_nvhcr_el2_fieldset_0_at_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_nv1">NV1, bit \[43\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_nv1_nv1">When FEAT_NV is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.NV1 under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.NV1 == `'1'`.

<span id="field_aarch64_nvhcr_el2_fieldset_0_nv1_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_nv">NV, bit \[42\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_nv_nv">When FEAT_NV is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.NV under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.NV == `'1'`.

<span id="field_aarch64_nvhcr_el2_fieldset_0_nv_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_api">API, bit \[41\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_api_api">When FEAT_PAuth is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.API under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.API == `'1'`.

<span id="field_aarch64_nvhcr_el2_fieldset_0_api_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_apk">APK, bit \[40\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_apk_apk">When FEAT_PAuth is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.APK under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.APK == `'1'`.

<span id="field_aarch64_nvhcr_el2_fieldset_0_apk_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_reserved">Bits \[39:38\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_tea">TEA, bit \[37\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_tea_tea">When FEAT_RAS is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TEA under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TEA == `'1'`.

<span id="field_aarch64_nvhcr_el2_fieldset_0_tea_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_terr">TERR, bit \[36\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_terr_terr">When FEAT_RAS is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TERR under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TERR == `'1'`.

<span id="field_aarch64_nvhcr_el2_fieldset_0_terr_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_tlor">TLOR, bit \[35\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_tlor_tlor">When FEAT_LOR is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TLOR under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TLOR == `'1'`.

<span id="field_aarch64_nvhcr_el2_fieldset_0_tlor_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_e2h">E2H, bit \[34\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_e2h_e2h">When FEAT_VHE is implemented and FEAT_E2H0 is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.E2H under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.E2H == `'1'`.

<span id="field_AArch64_NVHCR_EL2_fieldset_0_E2H_E2H">When FEAT_VHE is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.E2H under nested virtualization.

This field is <span class="small">RES1</span>.

<span id="field_aarch64_nvhcr_el2_fieldset_0_e2h_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_id">ID, bit \[33\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.ID under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.ID == `'1'`.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_cd">CD, bit \[32\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.CD under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.CD == `'1'`.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_rw">RW, bit \[31\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_rw_rw">When FEAT_AA32EL1 is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.RW under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcr_el2_fieldset_0_rw_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_trvm">TRVM, bit \[30\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TRVM under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TRVM == `'1'`.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_hcd">HCD, bit \[29\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_hcd_hcd">When EL3 is not implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.HCD under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - NVHCRMASK_EL2.HCD == `'1'`.

<span id="field_aarch64_nvhcr_el2_fieldset_0_hcd_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_tdz">TDZ, bit \[28\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TDZ under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TDZ == `'1'`.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_tge">TGE, bit \[27\]</span>  
Guest TGE control bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TGE == `'1'`.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_tvm">TVM, bit \[26\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TVM under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TVM == `'1'`.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_ttlb">TTLB, bit \[25\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TTLB under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TTLB == `'1'`.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_tpu">TPU, bit \[24\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TPU under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TPU == `'1'`.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_tpcp">TPCP, bit \[23\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TPCP under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TPCP == `'1'`.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_tsw">TSW, bit \[22\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TSW under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TSW == `'1'`.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_tacr">TACR, bit \[21\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TACR under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TACR == `'1'`.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_tidcp">TIDCP, bit \[20\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TIDCP under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TIDCP == `'1'`.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_tsc">TSC, bit \[19\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TSC under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TSC == `'1'`.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_tid3">TID3, bit \[18\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TID3 under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TID3 == `'1'`.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_tid2">TID2, bit \[17\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TID2 under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TID2 == `'1'`.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_tid1">TID1, bit \[16\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TID1 under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TID1 == `'1'`.

<!-- -->

<span id="fieldset_aarch64_nvhcr_el2_fieldset_0_tid0">TID0, bit \[15\]</span>  
<span id="field_aarch64_nvhcr_el2_fieldset_0_tid0_tid0">When FEAT_AA32 is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TID0 under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TID0 == `'1'`.

<span id="field_aarch64_nvhcr_el2_fieldset_0_tid0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_twe">TWE, bit \[14\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TWE under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TWE == `'1'`.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_twi">TWI, bit \[13\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TWI under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.TWI == `'1'`.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_dc">DC, bit \[12\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.DC under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.DC == `'1'`.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_bsu">BSU, bits \[11:10\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.BSU under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.BSU == `'1'`.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_fb">FB, bit \[9\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.FB under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.FB == `'1'`.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_vse">VSE, bit \[8\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.VSE under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.VSE == `'1'`.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_vi">VI, bit \[7\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.VI under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.VI == `'1'`.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_vf">VF, bit \[6\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.VF under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.VF == `'1'`.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_amo">AMO, bit \[5\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.AMO under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.AMO == `'1'`.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_imo">IMO, bit \[4\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.IMO under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.IMO == `'1'`.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_fmo">FMO, bit \[3\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.FMO under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.FMO == `'1'`.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_ptw">PTW, bit \[2\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.PTW under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.PTW == `'1'`.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_swio">SWIO, bit \[1\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.SWIO under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.SWIO == `'1'`.

<!-- -->

<span id="field_aarch64_nvhcr_el2_fieldset_0_vm">VM, bit \[0\]</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.VM under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRMASK_EL2.VM == `'1'`.

###### Accessing NVHCR_EL2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, NVHCR_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0001'` | `'0101'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_NV3) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR2_EL3().NV3En == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if IsFeatureImplemented(FEAT_NV3) && EffectiveHCRX_EL2_NVTGE() == '1' then
            X{64}(t) = NVMem(0x078);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_SCR2) && SCR2_EL3().NV3En == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadNVHCR_EL2();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadNVHCR_EL2();
    end;

###### `MSR NVHCR_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0001'` | `'0101'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_NV3) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR2_EL3().NV3En == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if IsFeatureImplemented(FEAT_NV3) && EffectiveHCRX_EL2_NVTGE() == '1' then
            NVMem(0x078) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_SCR2) && SCR2_EL3().NV3En == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteNVHCR_EL2(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteNVHCR_EL2(X{64}(t));
    end;

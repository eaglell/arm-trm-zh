##### ​D24.2.145
NVHCRX_EL2, Nested Virtual Extended Hypervisor Configuration
Register

##### D24.2.145 NVHCRX_EL2, Nested Virtual Extended Hypervisor Configuration Register

The NVHCRX_EL2 characteristics are:

Purpose  
Provides storage for a virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a> under nested virtualization.

<!-- -->

Configuration  
This register is present only when FEAT_NV3 is implemented, FEAT_SRMASK2 is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to NVHCRX_EL2 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
NVHCRX_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_nvhcrx_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89bb1?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89bb1" />

</div>

<span id="field_aarch64_nvhcrx_el2_fieldset_0_reserved">Bits \[63:37\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_fnb">FNB, bit \[36\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_fnb_fnb">When FEAT_TLBID is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.FNB under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.FNB == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_fnb_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_vtlbidosen">VTLBIDOSEn, bit \[35\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_vtlbidosen_vtlbidosen">When FEAT_TLBID is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.VTLBIDOSEn under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.VTLBIDOSEn == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_vtlbidosen_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_nvnttlbos">NVnTTLBOS, bit \[34\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_nvnttlbos_nvnttlbos">When FEAT_NV3 is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.NVnTTLBOS under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.NVnTTLBOS == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_nvnttlbos_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_nvnttlbis">NVnTTLBIS, bit \[33\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_nvnttlbis_nvnttlbis">When FEAT_NV3 is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.NVnTTLBIS under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.NVnTTLBIS == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_nvnttlbis_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_nvnttlb">NVnTTLB, bit \[32\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_nvnttlb_nvnttlb">When FEAT_NV3 is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.NVnTTLB under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.NVnTTLB == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_nvnttlb_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_fdit">FDIT, bit \[31\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_fdit_fdit">When FEAT_FDIT is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.FDIT under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.FDIT == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_fdit_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_AArch64_NVHCRX_EL2_fieldset_0_Reserved">Bits \[30:28\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_nvtge">NVTGE, bit \[27\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_nvtge_nvtge">When FEAT_NV3 is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.NVTGE under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.NVTGE == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_nvtge_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_srmasken">SRMASKEn, bit \[26\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_srmasken_srmasken">When FEAT_SRMASK is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.SRMASKEn under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.SRMASKEn == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_srmasken_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_vtlbiden">VTLBIDEn, bit \[25\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_vtlbiden_vtlbiden">When FEAT_TLBID is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.VTLBIDEn under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.VTLBIDEn == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_vtlbiden_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_pacmen">PACMEn, bit \[24\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_pacmen_pacmen">When FEAT_PAuth_LR is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.PACMEn under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.PACMEn == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_pacmen_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_enfpm">EnFPM, bit \[23\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_enfpm_enfpm">When FEAT_FPMR is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.EnFPM under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.EnFPM == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_enfpm_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_gcsen">GCSEn, bit \[22\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_gcsen_gcsen">When FEAT_GCS is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.GCSEn under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.GCSEn == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_gcsen_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_enidcp128">EnIDCP128, bit \[21\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_enidcp128_enidcp128">When FEAT_SYSREG128 is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.EnIDCP128 under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.EnIDCP128 == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_enidcp128_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_ensderr">EnSDERR, bit \[20\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_ensderr_ensderr">When FEAT_ADERR is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.EnSDERR under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.EnSDERR == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_ensderr_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_tmea">TMEA, bit \[19\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_tmea_tmea">When FEAT_DoubleFault2 is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.TMEA under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.TMEA == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_tmea_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_ensnerr">EnSNERR, bit \[18\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_ensnerr_ensnerr">When FEAT_ANERR is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.EnSNERR under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.EnSNERR == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_ensnerr_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_d128en">D128En, bit \[17\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_d128en_d128en">When FEAT_D128 is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.D128En under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.D128En == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_d128en_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_pttwi">PTTWI, bit \[16\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_pttwi_pttwi">When FEAT_THE is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.PTTWI under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.PTTWI == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_pttwi_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_sctlr2en">SCTLR2En, bit \[15\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_sctlr2en_sctlr2en">When FEAT_SCTLR2 is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.SCTLR2En under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.SCTLR2En == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_sctlr2en_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_tcr2en">TCR2En, bit \[14\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_tcr2en_tcr2en">When FEAT_TCR2 is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.TCR2En under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.TCR2En == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_tcr2en_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[13:12\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_mscen">MSCEn, bit \[11\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_mscen_mscen">When FEAT_MOPS is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.MSCEn under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.MSCEn == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_mscen_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_mce2">MCE2, bit \[10\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_mce2_mce2">When FEAT_MOPS is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.MCE2 under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.MCE2 == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_mce2_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_cmow">CMOW, bit \[9\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_cmow_cmow">When FEAT_CMOW is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.CMOW under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.CMOW == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_cmow_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_vfnmi">VFNMI, bit \[8\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_vfnmi_vfnmi">When FEAT_NMI is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.VFNMI under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.VFNMI == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_vfnmi_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_vinmi">VINMI, bit \[7\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_vinmi_vinmi">When FEAT_NMI is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.VINMI under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.VINMI == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_vinmi_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_tallint">TALLINT, bit \[6\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_tallint_tallint">When FEAT_NMI is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.TALLINT under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.TALLINT == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_tallint_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_smpme">SMPME, bit \[5\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_smpme_smpme">When FEAT_SME is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.SMPME under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.SMPME == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_smpme_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_fgtnxs">FGTnXS, bit \[4\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_fgtnxs_fgtnxs">When FEAT_XS is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.FGTnXS under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.FGTnXS == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_fgtnxs_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_fnxs">FnXS, bit \[3\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_fnxs_fnxs">When FEAT_XS is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.FnXS under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.FnXS == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_fnxs_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_enasr">EnASR, bit \[2\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_enasr_enasr">When FEAT_LS64_V is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.EnASR under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.EnASR == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_enasr_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_enals">EnALS, bit \[1\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_enals_enals">When FEAT_LS64 is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.EnALS under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.EnALS == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_enals_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrx_el2_fieldset_0_enas0">EnAS0, bit \[0\]</span>  
<span id="field_aarch64_nvhcrx_el2_fieldset_0_enas0_enas0">When FEAT_LS64_ACCDATA is implemented:</span>  
Storage for the virtual view of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.EnAS0 under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == `'1'`.
  - NVHCRXMASK_EL2.EnAS0 == `'1'`.

<span id="field_aarch64_nvhcrx_el2_fieldset_0_enas0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing NVHCRX_EL2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, NVHCRX_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0001'` | `'0101'` | `'001'` |

    if !(IsFeatureImplemented(FEAT_NV3) && IsFeatureImplemented(FEAT_SRMASK2) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR2_EL3().SRMASK2En == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if IsFeatureImplemented(FEAT_NV3) && EffectiveHCRX_EL2_NVTGE() == '1' then
            X{64}(t) = NVMem(0x0A0);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_SCR2) && SCR2_EL3().SRMASK2En == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadNVHCRX_EL2();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadNVHCRX_EL2();
    end;

###### `MSR NVHCRX_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0001'` | `'0101'` | `'001'` |

    if !(IsFeatureImplemented(FEAT_NV3) && IsFeatureImplemented(FEAT_SRMASK2) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR2_EL3().SRMASK2En == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if IsFeatureImplemented(FEAT_NV3) && EffectiveHCRX_EL2_NVTGE() == '1' then
            NVMem(0x0A0) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_SCR2) && SCR2_EL3().SRMASK2En == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteNVHCRX_EL2(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteNVHCRX_EL2(X{64}(t));
    end;

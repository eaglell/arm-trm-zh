##### ​D24.12.9
MPAMBWCAP_EL2, MPAM PE-side Maximum Bandwidth Limit
Virtualization Register

##### D24.12.9 MPAMBWCAP_EL2, MPAM PE-side Maximum Bandwidth Limit Virtualization Register

The MPAMBWCAP_EL2 characteristics are:

Purpose  
Allows software executing at EL2 to provide <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-9-MPAMBWCAP-EL2--MPAM-PE-side-Maximum-Bandwidth-Limit-Virtualization-Register?lang=en#reg_aarch64_mpambwcap_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-9-MPAMBWCAP-EL2--MPAM-PE-side-Maximum-Bandwidth-Limit-Virtualization-Register?lang=en#reg_aarch64_mpambwcap_el2">MPAMBWCAP_EL2</a>.CAP as an upper bound to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-6-MPAMBW1-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambw1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-6-MPAMBW1-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambw1_el1">MPAMBW1_EL1</a>.MAX.

If FEAT_SME is implemented, the upper bound also applies to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-11-MPAMBWSM-EL1--MPAM-Streaming-Mode-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambwsm_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-11-MPAMBWSM-EL1--MPAM-Streaming-Mode-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambwsm_el1">MPAMBWSM_EL1</a>.MAX when executing at EL1: the maximum bandwidth allowed for the PE is MIN(<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-11-MPAMBWSM-EL1--MPAM-Streaming-Mode-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambwsm_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-11-MPAMBWSM-EL1--MPAM-Streaming-Mode-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambwsm_el1">MPAMBWSM_EL1</a>.MAX, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-9-MPAMBWCAP-EL2--MPAM-PE-side-Maximum-Bandwidth-Limit-Virtualization-Register?lang=en#reg_aarch64_mpambwcap_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-9-MPAMBWCAP-EL2--MPAM-PE-side-Maximum-Bandwidth-Limit-Virtualization-Register?lang=en#reg_aarch64_mpambwcap_el2">MPAMBWCAP_EL2</a>.CAP).

If the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H,TGE} is not {1,1}:

- The upper bound also applies to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-5-MPAMBW0-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL0-?lang=en#reg_aarch64_mpambw0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-5-MPAMBW0-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL0-?lang=en#reg_aarch64_mpambw0_el1">MPAMBW0_EL1</a>.MAX: the maximum bandwidth allowed for the PE is MIN(<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-5-MPAMBW0-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL0-?lang=en#reg_aarch64_mpambw0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-5-MPAMBW0-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL0-?lang=en#reg_aarch64_mpambw0_el1">MPAMBW0_EL1</a>.MAX, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-9-MPAMBWCAP-EL2--MPAM-PE-side-Maximum-Bandwidth-Limit-Virtualization-Register?lang=en#reg_aarch64_mpambwcap_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-9-MPAMBWCAP-EL2--MPAM-PE-side-Maximum-Bandwidth-Limit-Virtualization-Register?lang=en#reg_aarch64_mpambwcap_el2">MPAMBWCAP_EL2</a>.CAP).
- If FEAT_SME is implemented, the upper bound also applies to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-11-MPAMBWSM-EL1--MPAM-Streaming-Mode-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambwsm_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-11-MPAMBWSM-EL1--MPAM-Streaming-Mode-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambwsm_el1">MPAMBWSM_EL1</a>.MAX when executing at EL0: the maximum bandwidth allowed for the PE is MIN(<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-11-MPAMBWSM-EL1--MPAM-Streaming-Mode-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambwsm_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-11-MPAMBWSM-EL1--MPAM-Streaming-Mode-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambwsm_el1">MPAMBWSM_EL1</a>.MAX, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-9-MPAMBWCAP-EL2--MPAM-PE-side-Maximum-Bandwidth-Limit-Virtualization-Register?lang=en#reg_aarch64_mpambwcap_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-9-MPAMBWCAP-EL2--MPAM-PE-side-Maximum-Bandwidth-Limit-Virtualization-Register?lang=en#reg_aarch64_mpambwcap_el2">MPAMBWCAP_EL2</a>.CAP).

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-9-MPAMBWCAP-EL2--MPAM-PE-side-Maximum-Bandwidth-Limit-Virtualization-Register?lang=en#reg_aarch64_mpambwcap_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-9-MPAMBWCAP-EL2--MPAM-PE-side-Maximum-Bandwidth-Limit-Virtualization-Register?lang=en#reg_aarch64_mpambwcap_el2">MPAMBWCAP_EL2</a>.ENABLED is 1, a PARTID that has used more than the lower of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-9-MPAMBWCAP-EL2--MPAM-PE-side-Maximum-Bandwidth-Limit-Virtualization-Register?lang=en#reg_aarch64_mpambwcap_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-9-MPAMBWCAP-EL2--MPAM-PE-side-Maximum-Bandwidth-Limit-Virtualization-Register?lang=en#reg_aarch64_mpambwcap_el2">MPAMBWCAP_EL2</a>.CAP and the applicable effective maximum-bandwidth limit is given no access to additional bandwidth.

<!-- -->

Configuration  
This register is present only when FEAT_MPAM_PE_BW_CTRL is implemented, MPAMIDR_EL1.HAS_HCR == `'1'`, and FEAT_AA64EL2 is implemented. Otherwise, direct accesses to MPAMBWCAP_EL2 are <span class="small">UNDEFINED</span>.

This register has no effect if EL2 is not enabled in the current Security state.

<!-- -->

Attributes  
MPAMBWCAP_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_mpambwcap_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a305?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a305" />

</div>

<span id="fieldset_aarch64_mpambwcap_el2_fieldset_0_hw_scale_enable">HW_SCALE_ENABLE, bit \[63\]</span>  
<span id="field_aarch64_mpambwcap_el2_fieldset_0_hw_scale_enable_hw_scale_enable">When MPAMBWIDR_EL1.HAS_HW_SCALE == `'1'`:</span>  
Enables hardware bandwidth scaling of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-9-MPAMBWCAP-EL2--MPAM-PE-side-Maximum-Bandwidth-Limit-Virtualization-Register?lang=en#reg_aarch64_mpambwcap_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-9-MPAMBWCAP-EL2--MPAM-PE-side-Maximum-Bandwidth-Limit-Virtualization-Register?lang=en#reg_aarch64_mpambwcap_el2">MPAMBWCAP_EL2</a>.CAP value.

| **HW_SCALE_ENABLE** | **Meaning**                                                                    |
|---------------------|--------------------------------------------------------------------------------|
| `'0'`               | PE-side memory bandwidth control hardware scaling for EL2 capping is disabled. |
| `'1'`               | PE-side memory bandwidth control hardware scaling for EL2 capping is enabled.  |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mpambwcap_el2_fieldset_0_hw_scale_enable_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_mpambwcap_el2_fieldset_0_enabled">ENABLED, bit \[62\]</span>  
Enables the PE-side memory bandwidth control capping by EL2.

| **ENABLED** | **Meaning**                                                      |
|-------------|------------------------------------------------------------------|
| `'0'`       | The PE-side memory bandwidth control capping by EL2 is disabled. |
| `'1'`       | The PE-side memory bandwidth control capping by EL2 is enabled.  |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_mpambwcap_el2_fieldset_0_reserved">Bits \[61:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_mpambwcap_el2_fieldset_0_cap">CAP, bits \[31:0\]</span>  
<span id="field_aarch64_mpambwcap_el2_fieldset_0_cap_cap">When MPAMBWIDR_EL1.HAS_HW_SCALE == `'1'` and MPAMBWCAP_EL2.HW_SCALE_ENABLE == `'1'`:</span>  
Upper bound to the maximum memory bandwidth allocated to the current PARTID in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-6-MPAMBW1-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambw1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-6-MPAMBW1-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambw1_el1">MPAMBW1_EL1</a>.MAX and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-5-MPAMBW0-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL0-?lang=en#reg_aarch64_mpambw0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-5-MPAMBW0-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL0-?lang=en#reg_aarch64_mpambw0_el1">MPAMBW0_EL1</a>.MAX.

If FEAT_SME is implemented, this upper bound also applies to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-11-MPAMBWSM-EL1--MPAM-Streaming-Mode-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambwsm_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-11-MPAMBWSM-EL1--MPAM-Streaming-Mode-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambwsm_el1">MPAMBWSM_EL1</a>.MAX.

The value is represented as a multiplier of the available bandwidth for the PE. The value is represented in base-2 fixed-point format.

Bits \[31:16\] represent the integer part of the value.

Bits \[15:(16 - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1">MPAMBWIDR_EL1</a>.BWA_WD)\] represent the fractional part of the value. When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1">MPAMBWIDR_EL1</a>.BWA_WD indicates a width less than 16 bits, bits \[(15 - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1">MPAMBWIDR_EL1</a>.BWA_WD):0\] are <span class="small">RES0</span>.

The effective maximum-bandwidth limit derived from the MAX field is capped by this upper bound.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_mpambwcap_el2_fieldset_0_cap_conditional">Otherwise</span>  
<span id="field_aarch64_mpambwcap_el2_fieldset_0_cap_conditional_reserved">Bits \[31:16\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_mpambwcap_el2_fieldset_0_cap_conditional_cap">CAP, bits \[15:0\]</span>  
Upper bound to the maximum memory bandwidth allocated to the current PARTID in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-6-MPAMBW1-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambw1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-6-MPAMBW1-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambw1_el1">MPAMBW1_EL1</a>.MAX and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-5-MPAMBW0-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL0-?lang=en#reg_aarch64_mpambw0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-5-MPAMBW0-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL0-?lang=en#reg_aarch64_mpambw0_el1">MPAMBW0_EL1</a>.MAX.

If FEAT_SME is implemented, this upper bound also applies to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-11-MPAMBWSM-EL1--MPAM-Streaming-Mode-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambwsm_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-11-MPAMBWSM-EL1--MPAM-Streaming-Mode-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambwsm_el1">MPAMBWSM_EL1</a>.MAX.

The value is represented as a fraction of the available bandwidth for the PE. The value is represented in base-2 fixed-point format.

Bits \[15:(16 - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1">MPAMBWIDR_EL1</a>.BWA_WD)\] represent the fractional part of the value. When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1">MPAMBWIDR_EL1</a>.BWA_WD indicates a width less than 16 bits, bits \[(15 - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1">MPAMBWIDR_EL1</a>.BWA_WD):0\] are <span class="small">RES0</span>.

The effective maximum-bandwidth limit derived from the MAX field is capped by this upper bound.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing MPAMBWCAP_EL2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, MPAMBWCAP_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1010'` | `'0101'` | `'110'` |

    if !(IsFeatureImplemented(FEAT_MPAM_PE_BW_CTRL) && MPAMIDR_EL1().HAS_HCR == '1' && IsFeatureImplemented(FEAT_AA64EL2)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && MPAMBW3_EL3().nTRAPLOWER == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            X{64}(t) = NVMem(0x910);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            if HaveEL(EL3) && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
                if EL3SDDUndef() then
                    Undefined();
                else
                    AArch64_SystemAccessTrap(EL3, 0x18);
                end;
            elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
                if EL3SDDUndef() then
                    Undefined();
                else
                    AArch64_SystemAccessTrap(EL3, 0x18);
                end;
            elsif HaveEL(EL3) && MPAMBW3_EL3().nTRAPLOWER == '0' then
                if EL3SDDUndef() then
                    Undefined();
                else
                    AArch64_SystemAccessTrap(EL3, 0x18);
                end;
            else
                AArch64_SystemAccessTrap(EL2, 0x18);
            end;
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && MPAMBW3_EL3().nTRAPLOWER == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadMPAMBWCAP_EL2();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadMPAMBWCAP_EL2();
    end;

###### `MSR MPAMBWCAP_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1010'` | `'0101'` | `'110'` |

    if !(IsFeatureImplemented(FEAT_MPAM_PE_BW_CTRL) && MPAMIDR_EL1().HAS_HCR == '1' && IsFeatureImplemented(FEAT_AA64EL2)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && MPAMBW3_EL3().nTRAPLOWER == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            NVMem(0x910) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            if HaveEL(EL3) && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
                if EL3SDDUndef() then
                    Undefined();
                else
                    AArch64_SystemAccessTrap(EL3, 0x18);
                end;
            elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
                if EL3SDDUndef() then
                    Undefined();
                else
                    AArch64_SystemAccessTrap(EL3, 0x18);
                end;
            elsif HaveEL(EL3) && MPAMBW3_EL3().nTRAPLOWER == '0' then
                if EL3SDDUndef() then
                    Undefined();
                else
                    AArch64_SystemAccessTrap(EL3, 0x18);
                end;
            else
                AArch64_SystemAccessTrap(EL2, 0x18);
            end;
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && MPAMBW3_EL3().nTRAPLOWER == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteMPAMBWCAP_EL2(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteMPAMBWCAP_EL2(X{64}(t));
    end;

##### ​D24.12.8
MPAMBW3_EL3, MPAM PE-side Maximum Bandwidth Control Register
(EL3)

##### D24.12.8 MPAMBW3_EL3, MPAM PE-side Maximum Bandwidth Control Register (EL3)

The MPAMBW3_EL3 characteristics are:

Purpose  
Enables software to configure a maximum fraction of memory bandwidth that the PE is permitted to use when executing at EL3 with its current PARTID.

<!-- -->

Configuration  
This register is present only when FEAT_MPAM_PE_BW_CTRL is implemented. Otherwise, direct accesses to MPAMBW3_EL3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
MPAMBW3_EL3 is a 64-bit register.

###### Field descriptions

<div id="aarch64_mpambw3_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a07c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a07c" />

</div>

<span id="fieldset_aarch64_mpambw3_el3_fieldset_0_hw_scale_enable">HW_SCALE_ENABLE, bit \[63\]</span>  
<span id="field_aarch64_mpambw3_el3_fieldset_0_hw_scale_enable_hw_scale_enable">When MPAMBWIDR_EL1.HAS_HW_SCALE == `'1'`:</span>  
Enables hardware bandwidth scaling of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-8-MPAMBW3-EL3--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL3-?lang=en#reg_aarch64_mpambw3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-8-MPAMBW3-EL3--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL3-?lang=en#reg_aarch64_mpambw3_el3">MPAMBW3_EL3</a>.MAX value.

| **HW_SCALE_ENABLE** | **Meaning**                                                           |
|---------------------|-----------------------------------------------------------------------|
| `'0'`               | PE-side memory bandwidth control hardware scaling at EL3 is disabled. |
| `'1'`               | PE-side memory bandwidth control hardware scaling at EL3 is enabled.  |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mpambw3_el3_fieldset_0_hw_scale_enable_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_mpambw3_el3_fieldset_0_enabled">ENABLED, bit \[62\]</span>  
Enables the PE-side memory bandwidth control when at EL3.

| **ENABLED** | **Meaning**                                              |
|-------------|----------------------------------------------------------|
| `'0'`       | The PE-side memory bandwidth control at EL3 is disabled. |
| `'1'`       | The PE-side memory bandwidth control at EL3 is enabled.  |

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

<!-- -->

<span id="field_aarch64_mpambw3_el3_fieldset_0_hardlim">HARDLIM, bit \[61\]</span>  
PE-side Maximum Bandwidth Limit Behavior Selection.

| **HARDLIM** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`       | Soft limit: when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-8-MPAMBW3-EL3--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL3-?lang=en#reg_aarch64_mpambw3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-8-MPAMBW3-EL3--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL3-?lang=en#reg_aarch64_mpambw3_el3">MPAMBW3_EL3</a>.MAX bandwidth is exceeded, the PE is unregulated unless the downstream memory path is saturated. It is <span class="small">IMPLEMENTATION DEFINED</span> how hardware determines when the downstream memory path is saturated.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `'1'`       | Hard limit: when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-8-MPAMBW3-EL3--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL3-?lang=en#reg_aarch64_mpambw3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-8-MPAMBW3-EL3--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL3-?lang=en#reg_aarch64_mpambw3_el3">MPAMBW3_EL3</a>.MAX bandwidth is exceeded, the PE does not use any more bandwidth until the memory bandwidth for the PE falls below <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-8-MPAMBW3-EL3--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL3-?lang=en#reg_aarch64_mpambw3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-8-MPAMBW3-EL3--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL3-?lang=en#reg_aarch64_mpambw3_el3">MPAMBW3_EL3</a>.MAX. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When MPAMBWIDR_EL1.MAX_LIM == `'01'`, access to this field is RAZ/WI.
- When MPAMBWIDR_EL1.MAX_LIM == `'10'`, access to this field is RAO/WI.
- When MPAMBWIDR_EL1.MAX_LIM == `'00'`, access to this field is RW.

<!-- -->

<span id="field_aarch64_mpambw3_el3_fieldset_0_reserved">Bits \[60:50\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_mpambw3_el3_fieldset_0_ntraplower">nTRAPLOWER, bit \[49\]</span>  
Traps accesses to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-7-MPAMBW2-EL2--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL2-?lang=en#reg_aarch64_mpambw2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-7-MPAMBW2-EL2--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL2-?lang=en#reg_aarch64_mpambw2_el2">MPAMBW2_EL2</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-9-MPAMBWCAP-EL2--MPAM-PE-side-Maximum-Bandwidth-Limit-Virtualization-Register?lang=en#reg_aarch64_mpambwcap_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-9-MPAMBWCAP-EL2--MPAM-PE-side-Maximum-Bandwidth-Limit-Virtualization-Register?lang=en#reg_aarch64_mpambwcap_el2">MPAMBWCAP_EL2</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-6-MPAMBW1-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambw1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-6-MPAMBW1-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambw1_el1">MPAMBW1_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-5-MPAMBW0-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL0-?lang=en#reg_aarch64_mpambw0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-5-MPAMBW0-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL0-?lang=en#reg_aarch64_mpambw0_el1">MPAMBW0_EL1</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1">MPAMBWIDR_EL1</a> from any lower EL to EL3.

If FEAT_SME is implemented, also traps accesses to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-11-MPAMBWSM-EL1--MPAM-Streaming-Mode-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambwsm_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-11-MPAMBWSM-EL1--MPAM-Streaming-Mode-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambwsm_el1">MPAMBWSM_EL1</a> from any lower EL to EL3.

<table>
<thead>
<tr class="header">
<th><strong>nTRAPLOWER</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>Accesses to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-7-MPAMBW2-EL2--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL2-?lang=en#reg_aarch64_mpambw2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-7-MPAMBW2-EL2--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL2-?lang=en#reg_aarch64_mpambw2_el2">MPAMBW2_EL2</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-9-MPAMBWCAP-EL2--MPAM-PE-side-Maximum-Bandwidth-Limit-Virtualization-Register?lang=en#reg_aarch64_mpambwcap_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-9-MPAMBWCAP-EL2--MPAM-PE-side-Maximum-Bandwidth-Limit-Virtualization-Register?lang=en#reg_aarch64_mpambwcap_el2">MPAMBWCAP_EL2</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-6-MPAMBW1-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambw1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-6-MPAMBW1-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambw1_el1">MPAMBW1_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-5-MPAMBW0-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL0-?lang=en#reg_aarch64_mpambw0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-5-MPAMBW0-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL0-?lang=en#reg_aarch64_mpambw0_el1">MPAMBW0_EL1</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1">MPAMBWIDR_EL1</a> from a lower EL are trapped to EL3 with EC syndrome value <code>0x18</code>.</p>
<p>If FEAT_SME is implemented, accesses to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-11-MPAMBWSM-EL1--MPAM-Streaming-Mode-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambwsm_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-11-MPAMBWSM-EL1--MPAM-Streaming-Mode-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambwsm_el1">MPAMBWSM_EL1</a> from a lower EL are trapped to EL3 with EC syndrome value <code>0x18</code>.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>Accesses to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-7-MPAMBW2-EL2--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL2-?lang=en#reg_aarch64_mpambw2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-7-MPAMBW2-EL2--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL2-?lang=en#reg_aarch64_mpambw2_el2">MPAMBW2_EL2</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-9-MPAMBWCAP-EL2--MPAM-PE-side-Maximum-Bandwidth-Limit-Virtualization-Register?lang=en#reg_aarch64_mpambwcap_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-9-MPAMBWCAP-EL2--MPAM-PE-side-Maximum-Bandwidth-Limit-Virtualization-Register?lang=en#reg_aarch64_mpambwcap_el2">MPAMBWCAP_EL2</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-6-MPAMBW1-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambw1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-6-MPAMBW1-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambw1_el1">MPAMBW1_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-5-MPAMBW0-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL0-?lang=en#reg_aarch64_mpambw0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-5-MPAMBW0-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL0-?lang=en#reg_aarch64_mpambw0_el1">MPAMBW0_EL1</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1">MPAMBWIDR_EL1</a> from a lower EL are not trapped by this mechanism.</p>
<p>If FEAT_SME is implemented, accesses to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-11-MPAMBWSM-EL1--MPAM-Streaming-Mode-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambwsm_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-11-MPAMBWSM-EL1--MPAM-Streaming-Mode-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambwsm_el1">MPAMBWSM_EL1</a> from a lower EL are not trapped by this mechanism.</p></td>
</tr>
</tbody>
</table>

> #### Note
>
> This trap is higher priority than any of the traps controlled by MPAM \_EL2 registers.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

<!-- -->

<span id="field_AArch64_MPAMBW3_EL3_fieldset_0_Reserved">Bits \[48:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_mpambw3_el3_fieldset_0_max">MAX, bits \[31:0\]</span>  
<span id="field_aarch64_mpambw3_el3_fieldset_0_max_max">When MPAMBWIDR_EL1.HAS_HW_SCALE == `'1'` and MPAMBW3_EL3.HW_SCALE_ENABLE == `'1'`:</span>  
Maximum memory bandwidth allocated to the PE when executing at EL3 with its current PARTID.

The value is represented as a multiplier of the available bandwidth for the PE. The value is represented in base-2 fixed-point format.

Bits \[31:16\] represent the integer part of the value.

Bits \[15:(16 - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1">MPAMBWIDR_EL1</a>.BWA_WD)\] represent the fractional part of the value. When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1">MPAMBWIDR_EL1</a>.BWA_WD indicates a width less than 16 bits, bits \[(15 - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1">MPAMBWIDR_EL1</a>.BWA_WD):0\] are <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_mpambw3_el3_fieldset_0_max_conditional">Otherwise</span>  
<span id="field_aarch64_mpambw3_el3_fieldset_0_max_conditional_reserved">Bits \[31:16\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_mpambw3_el3_fieldset_0_max_conditional_max">MAX, bits \[15:0\]</span>  
Maximum memory bandwidth allocated to the PE when executing at EL3 with its current PARTID.

The value is represented as a fraction of the available bandwidth for the PE. The value is represented in base-2 fixed-point format.

Bits \[15:(16 - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1">MPAMBWIDR_EL1</a>.BWA_WD)\] represent the fractional part of the value. When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1">MPAMBWIDR_EL1</a>.BWA_WD indicates a width less than 16 bits, bits \[(15 - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1">MPAMBWIDR_EL1</a>.BWA_WD):0\] are <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing MPAMBW3_EL3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, MPAMBW3_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'1010'` | `'0101'` | `'100'` |

    if !IsFeatureImplemented(FEAT_MPAM_PE_BW_CTRL) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadMPAMBW3_EL3();
    end;

###### `MSR MPAMBW3_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'1010'` | `'0101'` | `'100'` |

    if !IsFeatureImplemented(FEAT_MPAM_PE_BW_CTRL) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        DirectWriteMPAMBW3_EL3(X{64}(t));
    end;

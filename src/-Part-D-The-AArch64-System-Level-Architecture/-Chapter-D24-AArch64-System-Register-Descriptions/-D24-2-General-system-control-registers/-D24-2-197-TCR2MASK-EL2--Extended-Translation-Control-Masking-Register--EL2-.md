##### ​D24.2.197
TCR2MASK_EL2, Extended Translation Control Masking Register
(EL2)

##### D24.2.197 TCR2MASK_EL2, Extended Translation Control Masking Register (EL2)

The TCR2MASK_EL2 characteristics are:

Purpose  
Mask register to prevent updates of fields in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a> on writes.

<!-- -->

Configuration  
This register is present only when FEAT_SRMASK is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to TCR2MASK_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

This register has no effect if EL2 is not enabled in the current Security state.

<!-- -->

Attributes  
TCR2MASK_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_tcr2mask_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a36f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a36f" />

</div>

<span id="field_aarch64_tcr2mask_el2_fieldset_0_reserved">Bits \[63:19\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_tcr2mask_el2_fieldset_0_fng1">FNG1, bit \[18\]</span>  
<span id="field_aarch64_tcr2mask_el2_fieldset_0_fng1_fng1">When FEAT_ASID2 is implemented:</span>  
Mask bit for FNG1.

| **FNG1** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.FNG1 is writable.     |
| `'1'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.FNG1 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_tcr2mask_el2_fieldset_0_fng1_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_tcr2mask_el2_fieldset_0_fng0">FNG0, bit \[17\]</span>  
<span id="field_aarch64_tcr2mask_el2_fieldset_0_fng0_fng0">When FEAT_ASID2 is implemented:</span>  
Mask bit for FNG0.

| **FNG0** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.FNG0 is writable.     |
| `'1'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.FNG0 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_tcr2mask_el2_fieldset_0_fng0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_tcr2mask_el2_fieldset_0_a2">A2, bit \[16\]</span>  
<span id="field_aarch64_tcr2mask_el2_fieldset_0_a2_a2">When FEAT_ASID2 is implemented:</span>  
Mask bit for A2.

| **A2** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|--------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.A2 is writable.     |
| `'1'`  | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.A2 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_tcr2mask_el2_fieldset_0_a2_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_tcr2mask_el2_fieldset_0_disch1">DisCH1, bit \[15\]</span>  
<span id="field_aarch64_tcr2mask_el2_fieldset_0_disch1_disch1">When FEAT_D128 is implemented:</span>  
Mask bit for DisCH1.

| **DisCH1** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`      | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.DisCH1 is writable.     |
| `'1'`      | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.DisCH1 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_tcr2mask_el2_fieldset_0_disch1_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_tcr2mask_el2_fieldset_0_disch0">DisCH0, bit \[14\]</span>  
<span id="field_aarch64_tcr2mask_el2_fieldset_0_disch0_disch0">When FEAT_D128 is implemented:</span>  
Mask bit for DisCH0.

| **DisCH0** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`      | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.DisCH0 is writable.     |
| `'1'`      | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.DisCH0 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_tcr2mask_el2_fieldset_0_disch0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_tcr2mask_el2_fieldset_0_amec1">AMEC1, bit \[13\]</span>  
<span id="field_aarch64_tcr2mask_el2_fieldset_0_amec1_amec1">When FEAT_MEC is implemented:</span>  
Mask bit for AMEC1.

| **AMEC1** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.AMEC1 is writable.     |
| `'1'`     | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.AMEC1 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_tcr2mask_el2_fieldset_0_amec1_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_tcr2mask_el2_fieldset_0_amec0">AMEC0, bit \[12\]</span>  
<span id="field_aarch64_tcr2mask_el2_fieldset_0_amec0_amec0">When FEAT_MEC is implemented:</span>  
Mask bit for AMEC0.

| **AMEC0** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.AMEC0 is writable.     |
| `'1'`     | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.AMEC0 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_tcr2mask_el2_fieldset_0_amec0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_tcr2mask_el2_fieldset_0_haft">HAFT, bit \[11\]</span>  
<span id="field_aarch64_tcr2mask_el2_fieldset_0_haft_haft">When FEAT_HAFT is implemented:</span>  
Mask bit for HAFT.

| **HAFT** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.HAFT is writable.     |
| `'1'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.HAFT is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_tcr2mask_el2_fieldset_0_haft_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_tcr2mask_el2_fieldset_0_pttwi">PTTWI, bit \[10\]</span>  
<span id="field_aarch64_tcr2mask_el2_fieldset_0_pttwi_pttwi">When FEAT_THE is implemented:</span>  
Mask bit for PTTWI.

| **PTTWI** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.PTTWI is writable.     |
| `'1'`     | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.PTTWI is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_tcr2mask_el2_fieldset_0_pttwi_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_AArch64_TCR2MASK_EL2_fieldset_0_Reserved">Bits \[9:6\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_tcr2mask_el2_fieldset_0_d128">D128, bit \[5\]</span>  
<span id="field_aarch64_tcr2mask_el2_fieldset_0_d128_d128">When FEAT_D128 is implemented:</span>  
Mask bit for D128.

| **D128** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.D128 is writable.     |
| `'1'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.D128 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_tcr2mask_el2_fieldset_0_d128_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_tcr2mask_el2_fieldset_0_aie">AIE, bit \[4\]</span>  
<span id="field_aarch64_tcr2mask_el2_fieldset_0_aie_aie">When FEAT_AIE is implemented:</span>  
Mask bit for AIE.

| **AIE** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.AIE is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.AIE is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_tcr2mask_el2_fieldset_0_aie_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_tcr2mask_el2_fieldset_0_poe">POE, bit \[3\]</span>  
<span id="field_aarch64_tcr2mask_el2_fieldset_0_poe_poe">When FEAT_S1POE is implemented:</span>  
Mask bit for POE.

| **POE** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.POE is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.POE is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_tcr2mask_el2_fieldset_0_poe_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_tcr2mask_el2_fieldset_0_e0poe">E0POE, bit \[2\]</span>  
<span id="field_aarch64_tcr2mask_el2_fieldset_0_e0poe_e0poe">When FEAT_S1POE is implemented:</span>  
Mask bit for E0POE.

| **E0POE** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.E0POE is writable.     |
| `'1'`     | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.E0POE is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_tcr2mask_el2_fieldset_0_e0poe_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_tcr2mask_el2_fieldset_0_pie">PIE, bit \[1\]</span>  
<span id="field_aarch64_tcr2mask_el2_fieldset_0_pie_pie">When FEAT_S1PIE is implemented:</span>  
Mask bit for PIE.

| **PIE** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.PIE is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.PIE is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_tcr2mask_el2_fieldset_0_pie_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_tcr2mask_el2_fieldset_0_pnch">PnCH, bit \[0\]</span>  
<span id="field_aarch64_tcr2mask_el2_fieldset_0_pnch_pnch">When FEAT_THE is implemented:</span>  
Mask bit for PnCH.

| **PnCH** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.PnCH is writable.     |
| `'1'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.PnCH is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_tcr2mask_el2_fieldset_0_pnch_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TCR2MASK_EL2

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.E2H is 1, without explicit synchronization, accesses from EL2 using the accessor name `TCR2MASK_EL2` or `TCR2MASK_EL1` are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TCR2MASK_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0010'` | `'0111'` | `'011'` |

    if !(IsFeatureImplemented(FEAT_SRMASK) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().SRMASKEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().SRMASKEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadTCR2MASK_EL2();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadTCR2MASK_EL2();
    end;

###### `MSR TCR2MASK_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0010'` | `'0111'` | `'011'` |

    if !(IsFeatureImplemented(FEAT_SRMASK) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().SRMASKEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().SRMASKEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif !IsZero(TCR2MASK_EL2()) then
            Undefined();
        else
            DirectWriteTCR2MASK_EL2(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteTCR2MASK_EL2(X{64}(t));
    end;

###### `MRS <Xt>, TCR2MASK_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0010'` | `'0111'` | `'011'` |

    if !(IsFeatureImplemented(FEAT_SRMASK) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().SRMASKEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HFGRTR2_EL2().nTCR2MASK_EL1 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && (!IsHCRXEL2Enabled() || HCRX_EL2().SRMASKEn == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().SRMASKEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            X{64}(t) = NVMem(0x338);
        else
            X{64}(t) = DirectReadTCR2MASK_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().SRMASKEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif ELIsInHost(EL2) then
            X{64}(t) = DirectReadTCR2MASK_EL2();
        else
            X{64}(t) = DirectReadTCR2MASK_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadTCR2MASK_EL1();
    end;

###### `MSR TCR2MASK_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0010'` | `'0111'` | `'011'` |

    if !(IsFeatureImplemented(FEAT_SRMASK) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().SRMASKEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HFGWTR2_EL2().nTCR2MASK_EL1 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && (!IsHCRXEL2Enabled() || HCRX_EL2().SRMASKEn == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().SRMASKEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            NVMem(0x338) = X{64}(t);
        elsif !IsZero(TCR2MASK_EL1()) then
            Undefined();
        else
            DirectWriteTCR2MASK_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().SRMASKEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif ELIsInHost(EL2) then
            if !IsZero(TCR2MASK_EL2()) then
                Undefined();
            else
                DirectWriteTCR2MASK_EL2(X{64}(t));
            end;
        else
            DirectWriteTCR2MASK_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteTCR2MASK_EL1(X{64}(t));
    end;

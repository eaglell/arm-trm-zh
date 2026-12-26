##### ​H9.3.62
TRCRSCTLR<n>, Trace Resource Selection Control Register
<n>, n = 2 - 31

##### H9.3.62 TRCRSCTLR\<n\>, Trace Resource Selection Control Register \<n\>, n = 2 - 31

The TRCRSCTLR\<n\> characteristics are:

Purpose  
Controls the selection of the resources in the trace unit.

<!-- -->

Configuration  
External register TRCRSCTLR\<n\> bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR&lt;n&gt;[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCRSCTLR\<n\> are <span class="small">RES0</span>.

Resource selector 0 always returns FALSE.

Resource selector 1 always returns TRUE.

Resource selectors are implemented in pairs. Each odd numbered resource selector is part of a pair with the even numbered resource selector that is numbered as one less than it. For example, resource selectors 2 and 3 form a pair.

<!-- -->

Attributes  
TRCRSCTLR\<n\> is a 32-bit register.

###### Field descriptions

<div id="ext_trcrsctlrn_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af45?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af45" />

</div>

<span id="field_ext_trcrsctlrn_fieldset_0_reserved">Bits \[31:22\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trcrsctlrn_fieldset_0_pairinv">PAIRINV, bit \[21\]</span>  
<span id="field_ext_trcrsctlrn_fieldset_0_pairinv_pairinv">When n is even:</span>  
Controls whether the combined result from a resource selector pair is inverted.

| **PAIRINV** | **Meaning**                                                    |
|-------------|----------------------------------------------------------------|
| `'0'`       | Do not invert the combined output of the 2 resource selectors. |
| `'1'`       | Invert the combined output of the 2 resource selectors.        |

If:

- A is the register TRCRSCTLR\<n\>.
- B is the register TRCRSCTLR\<n+1\>.

Then the combined output of the 2 resource selectors A and B depends on the value of (A.PAIRINV, A.INV, B.INV) as follows:

- `'000'` -\> A and B.
- `'001'` -\> Reserved.
- `'010'` -\> not(A) and B.
- `'011'` -\> not(A) and not(B).
- `'100'` -\> not(A) or not(B).
- `'101'` -\> not(A) or B.
- `'110'` -\> Reserved.
- `'111'` -\> A or B.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_trcrsctlrn_fieldset_0_pairinv_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcrsctlrn_fieldset_0_inv">INV, bit \[20\]</span>  
Controls whether the resource, that TRCRSCTLR\<n\>.GROUP and TRCRSCTLR\<n\>.SELECT selects, is inverted.

| **INV** | **Meaning**                                |
|---------|--------------------------------------------|
| `'0'`   | Do not invert the output of this selector. |
| `'1'`   | Invert the output of this selector.        |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_ext_trcrsctlrn_fieldset_0_group">GROUP, bits \[19:16\]</span>  
Selects a group of resources.

| **GROUP** | **Meaning**                             | **SELECT**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-----------|-----------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`  | External Input Selectors.               | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#fieldset_ext_trcrsctlrn_fieldset_0_select_fieldset_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#fieldset_ext_trcrsctlrn_fieldset_0_select_fieldset_0">SELECT encoding for External Input Selectors</a>               |
| `'0001'`  | PE Comparator Inputs.                   | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#fieldset_ext_trcrsctlrn_fieldset_0_select_fieldset_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#fieldset_ext_trcrsctlrn_fieldset_0_select_fieldset_1">SELECT encoding for PE Comparator Inputs</a>                   |
| `'0010'`  | Counters and Sequencer.                 | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#fieldset_ext_trcrsctlrn_fieldset_0_select_fieldset_2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#fieldset_ext_trcrsctlrn_fieldset_0_select_fieldset_2">SELECT encoding for Counters and Sequencer</a>                 |
| `'0011'`  | Single-shot Comparator Controls.        | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#fieldset_ext_trcrsctlrn_fieldset_0_select_fieldset_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#fieldset_ext_trcrsctlrn_fieldset_0_select_fieldset_3">SELECT encoding for Single-shot Comparator Controls</a>        |
| `'0100'`  | Single Address Comparators.             | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#fieldset_ext_trcrsctlrn_fieldset_0_select_fieldset_4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#fieldset_ext_trcrsctlrn_fieldset_0_select_fieldset_4">SELECT encoding for Single Address Comparators</a>             |
| `'0101'`  | Address Range Comparators.              | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#fieldset_ext_trcrsctlrn_fieldset_0_select_fieldset_5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#fieldset_ext_trcrsctlrn_fieldset_0_select_fieldset_5">SELECT encoding for Address Range Comparators</a>              |
| `'0110'`  | Context Identifier Comparators.         | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#fieldset_ext_trcrsctlrn_fieldset_0_select_fieldset_6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#fieldset_ext_trcrsctlrn_fieldset_0_select_fieldset_6">SELECT encoding for Context Identifier Comparators</a>         |
| `'0111'`  | Virtual Context Identifier Comparators. | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#fieldset_ext_trcrsctlrn_fieldset_0_select_fieldset_7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#fieldset_ext_trcrsctlrn_fieldset_0_select_fieldset_7">SELECT encoding for Virtual Context Identifier Comparators</a> |

All other values are reserved.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_ext_trcrsctlrn_fieldset_0_select">SELECT, bits \[15:0\]</span>  
Resource Specific Controls. Contains the controls specific to the resource group selected by GROUP, described in the following sections.

<span id="fieldset_ext_trcrsctlrn_fieldset_0_select_fieldset_0">SELECT encoding for External Input Selectors</span>  
<div id="ext_trcrsctlrn_fieldset_0_select_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a3cf?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a3cf" />

</div>

<span id="field_ext_trcrsctlrn_fieldset_0_select_fieldset_0_reserved">Bits \[15:4\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_ext_trcrsctlrn_fieldset_0_select_fieldset_0_extinm">EXTIN\[\<m\>\], bit \[m\], for m = 3 to 0</span>  
Selects one or more External Inputs.

| **EXTIN\[\<m\>\]** | **Meaning**         |
|--------------------|---------------------|
| `'0'`              | Ignore EXTIN \<m\>. |
| `'1'`              | Select EXTIN \<m\>. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When m \>= UInt(TRCIDR5.NUMEXTINSEL), access to this field is <span class="small">RES0</span>.

<span id="fieldset_ext_trcrsctlrn_fieldset_0_select_fieldset_1">SELECT encoding for PE Comparator Inputs</span>  
<div id="ext_trcrsctlrn_fieldset_0_select_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b84?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b84" />

</div>

<span id="field_ext_trcrsctlrn_fieldset_0_select_fieldset_1_reserved">Bits \[15:8\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_ext_trcrsctlrn_fieldset_0_select_fieldset_1_pecompm">PECOMP\[\<m\>\], bit \[m\], for m = 7 to 0</span>  
Selects one or more PE Comparator Inputs.

| **PECOMP\[\<m\>\]** | **Meaning**                       |
|---------------------|-----------------------------------|
| `'0'`               | Ignore PE Comparator Input \<m\>. |
| `'1'`               | Select PE Comparator Input \<m\>. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When m \>= UInt(TRCIDR4.NUMPC), access to this field is <span class="small">RES0</span>.

<span id="fieldset_ext_trcrsctlrn_fieldset_0_select_fieldset_2">SELECT encoding for Counters and Sequencer</span>  
<div id="ext_trcrsctlrn_fieldset_0_select_fieldset_2_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a2ea?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a2ea" />

</div>

<span id="field_ext_trcrsctlrn_fieldset_0_select_fieldset_2_reserved">Bits \[15:8\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_ext_trcrsctlrn_fieldset_0_select_fieldset_2_sequencerm">SEQUENCER\[\<m\>\], bit \[m+4\], for m = 3 to 0</span>  
Sequencer states.

| **SEQUENCER\[\<m\>\]** | **Meaning**                   |
|------------------------|-------------------------------|
| `'0'`                  | Ignore Sequencer state \<m\>. |
| `'1'`                  | Select Sequencer state \<m\>. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When m \>= UInt(TRCIDR5.NUMSEQSTATE), access to this field is <span class="small">RES0</span>.

<span id="field_ext_trcrsctlrn_fieldset_0_select_fieldset_2_countersm">COUNTERS\[\<m\>\], bit \[m\], for m = 3 to 0</span>  
Counters resources at zero.

| **COUNTERS\[\<m\>\]** | **Meaning**                   |
|-----------------------|-------------------------------|
| `'0'`                 | Ignore Counter \<m\>.         |
| `'1'`                 | Select Counter \<m\> is zero. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When m \>= UInt(TRCIDR5.NUMCNTR), access to this field is <span class="small">RES0</span>.

<span id="fieldset_ext_trcrsctlrn_fieldset_0_select_fieldset_3">SELECT encoding for Single-shot Comparator Controls</span>  
<div id="ext_trcrsctlrn_fieldset_0_select_fieldset_3_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a683?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a683" />

</div>

<span id="field_ext_trcrsctlrn_fieldset_0_select_fieldset_3_reserved">Bits \[15:8\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_ext_trcrsctlrn_fieldset_0_select_fieldset_3_single_shotm">SINGLE_SHOT\[\<m\>\], bit \[m\], for m = 7 to 0</span>  
Selects one or more Single-shot Comparator Controls.

| **SINGLE_SHOT\[\<m\>\]** | **Meaning**                                  |
|--------------------------|----------------------------------------------|
| `'0'`                    | Ignore Single-shot Comparator Control \<m\>. |
| `'1'`                    | Select Single-shot Comparator Control \<m\>. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When m \>= UInt(TRCIDR4.NUMSSCC), access to this field is <span class="small">RES0</span>.

<span id="fieldset_ext_trcrsctlrn_fieldset_0_select_fieldset_4">SELECT encoding for Single Address Comparators</span>  
<div id="ext_trcrsctlrn_fieldset_0_select_fieldset_4_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ef9?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ef9" />

</div>

<span id="field_ext_trcrsctlrn_fieldset_0_select_fieldset_4_sacm">SAC\[\<m\>\], bit \[m\], for m = 15 to 0</span>  
Selects one or more Single Address Comparators.

| **SAC\[\<m\>\]** | **Meaning**                             |
|------------------|-----------------------------------------|
| `'0'`            | Ignore Single Address Comparator \<m\>. |
| `'1'`            | Select Single Address Comparator \<m\>. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When m \>= 2 \* UInt(TRCIDR4.NUMACPAIRS), access to this field is <span class="small">RES0</span>.

<span id="fieldset_ext_trcrsctlrn_fieldset_0_select_fieldset_5">SELECT encoding for Address Range Comparators</span>  
<div id="ext_trcrsctlrn_fieldset_0_select_fieldset_5_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b267?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b267" />

</div>

<span id="field_ext_trcrsctlrn_fieldset_0_select_fieldset_5_reserved">Bits \[15:8\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_ext_trcrsctlrn_fieldset_0_select_fieldset_5_arcm">ARC\[\<m\>\], bit \[m\], for m = 7 to 0</span>  
Selects one or more Address Range Comparators.

| **ARC\[\<m\>\]** | **Meaning**                            |
|------------------|----------------------------------------|
| `'0'`            | Ignore Address Range Comparator \<m\>. |
| `'1'`            | Select Address Range Comparator \<m\>. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When m \>= UInt(TRCIDR4.NUMACPAIRS), access to this field is <span class="small">RES0</span>.

<span id="fieldset_ext_trcrsctlrn_fieldset_0_select_fieldset_6">SELECT encoding for Context Identifier Comparators</span>  
<div id="ext_trcrsctlrn_fieldset_0_select_fieldset_6_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a804?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a804" />

</div>

<span id="field_ext_trcrsctlrn_fieldset_0_select_fieldset_6_reserved">Bits \[15:8\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_ext_trcrsctlrn_fieldset_0_select_fieldset_6_cidm">CID\[\<m\>\], bit \[m\], for m = 7 to 0</span>  
Selects one or more Context Identifier Comparators.

| **CID\[\<m\>\]** | **Meaning**                                 |
|------------------|---------------------------------------------|
| `'0'`            | Ignore Context Identifier Comparator \<m\>. |
| `'1'`            | Select Context Identifier Comparator \<m\>. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When m \>= UInt(TRCIDR4.NUMCIDC), access to this field is <span class="small">RES0</span>.

<span id="fieldset_ext_trcrsctlrn_fieldset_0_select_fieldset_7">SELECT encoding for Virtual Context Identifier Comparators</span>  
<div id="ext_trcrsctlrn_fieldset_0_select_fieldset_7_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a3d7?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a3d7" />

</div>

<span id="field_ext_trcrsctlrn_fieldset_0_select_fieldset_7_reserved">Bits \[15:8\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_ext_trcrsctlrn_fieldset_0_select_fieldset_7_vmidm">VMID\[\<m\>\], bit \[m\], for m = 7 to 0</span>  
Selects one or more Virtual Context Identifier Comparators.

| **VMID\[\<m\>\]** | **Meaning**                                         |
|-------------------|-----------------------------------------------------|
| `'0'`             | Ignore Virtual Context Identifier Comparator \<m\>. |
| `'1'`             | Select Virtual Context Identifier Comparator \<m\>. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When m \>= UInt(TRCIDR4.NUMVMIDC), access to this field is <span class="small">RES0</span>.

###### Accessing TRCRSCTLR\<n\>

Must be programmed if any of the following are true:

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-16-TRCCNTCTLR-n---Trace-Counter-Control-Register--n---n---0---3?lang=en#reg_ext_trccntctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-16-TRCCNTCTLR-n---Trace-Counter-Control-Register--n---n---0---3?lang=en#reg_ext_trccntctlrn">TRCCNTCTLR&lt;a&gt;</a>.RLDEVENT_TYPE == 0 and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-16-TRCCNTCTLR-n---Trace-Counter-Control-Register--n---n---0---3?lang=en#reg_ext_trccntctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-16-TRCCNTCTLR-n---Trace-Counter-Control-Register--n---n---0---3?lang=en#reg_ext_trccntctlrn">TRCCNTCTLR&lt;a&gt;</a>.RLDEVENT_SEL == n.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-16-TRCCNTCTLR-n---Trace-Counter-Control-Register--n---n---0---3?lang=en#reg_ext_trccntctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-16-TRCCNTCTLR-n---Trace-Counter-Control-Register--n---n---0---3?lang=en#reg_ext_trccntctlrn">TRCCNTCTLR&lt;a&gt;</a>.RLDEVENT_TYPE == 1 and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-16-TRCCNTCTLR-n---Trace-Counter-Control-Register--n---n---0---3?lang=en#reg_ext_trccntctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-16-TRCCNTCTLR-n---Trace-Counter-Control-Register--n---n---0---3?lang=en#reg_ext_trccntctlrn">TRCCNTCTLR&lt;a&gt;</a>.RLDEVENT_SEL == n/2.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-16-TRCCNTCTLR-n---Trace-Counter-Control-Register--n---n---0---3?lang=en#reg_ext_trccntctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-16-TRCCNTCTLR-n---Trace-Counter-Control-Register--n---n---0---3?lang=en#reg_ext_trccntctlrn">TRCCNTCTLR&lt;a&gt;</a>.CNTEVENT_TYPE == 0 and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-16-TRCCNTCTLR-n---Trace-Counter-Control-Register--n---n---0---3?lang=en#reg_ext_trccntctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-16-TRCCNTCTLR-n---Trace-Counter-Control-Register--n---n---0---3?lang=en#reg_ext_trccntctlrn">TRCCNTCTLR&lt;a&gt;</a>.CNTEVENT_SEL == n.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-16-TRCCNTCTLR-n---Trace-Counter-Control-Register--n---n---0---3?lang=en#reg_ext_trccntctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-16-TRCCNTCTLR-n---Trace-Counter-Control-Register--n---n---0---3?lang=en#reg_ext_trccntctlrn">TRCCNTCTLR&lt;a&gt;</a>.CNTEVENT_TYPE == 1 and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-16-TRCCNTCTLR-n---Trace-Counter-Control-Register--n---n---0---3?lang=en#reg_ext_trccntctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-16-TRCCNTCTLR-n---Trace-Counter-Control-Register--n---n---0---3?lang=en#reg_ext_trccntctlrn">TRCCNTCTLR&lt;a&gt;</a>.CNTEVENT_SEL == n/2.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r">TRCEVENTCTL0R</a>.EVENT0_TYPE == 0 and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r">TRCEVENTCTL0R</a>.EVENT0_SEL == n.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r">TRCEVENTCTL0R</a>.EVENT0_TYPE == 1 and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r">TRCEVENTCTL0R</a>.EVENT0_SEL == n/2.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r">TRCEVENTCTL0R</a>.EVENT1_TYPE == 0 and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r">TRCEVENTCTL0R</a>.EVENT1_SEL == n.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r">TRCEVENTCTL0R</a>.EVENT1_TYPE == 1 and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r">TRCEVENTCTL0R</a>.EVENT1_SEL == n/2.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r">TRCEVENTCTL0R</a>.EVENT2_TYPE == 0 and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r">TRCEVENTCTL0R</a>.EVENT2_SEL == n.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r">TRCEVENTCTL0R</a>.EVENT2_TYPE == 1 and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r">TRCEVENTCTL0R</a>.EVENT2_SEL == n/2.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r">TRCEVENTCTL0R</a>.EVENT3_TYPE == 0 and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r">TRCEVENTCTL0R</a>.EVENT3_SEL == n.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r">TRCEVENTCTL0R</a>.EVENT3_TYPE == 1 and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-26-TRCEVENTCTL0R--Trace-Event-Control-0-Register?lang=en#reg_ext_trceventctl0r">TRCEVENTCTL0R</a>.EVENT3_SEL == n/2.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-64-TRCSEQEVR-n---Trace-Sequencer-State-Transition-Control-Register--n---n---0---2?lang=en#reg_ext_trcseqevrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-64-TRCSEQEVR-n---Trace-Sequencer-State-Transition-Control-Register--n---n---0---2?lang=en#reg_ext_trcseqevrn">TRCSEQEVR&lt;a&gt;</a>.B_TYPE == 0 and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-64-TRCSEQEVR-n---Trace-Sequencer-State-Transition-Control-Register--n---n---0---2?lang=en#reg_ext_trcseqevrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-64-TRCSEQEVR-n---Trace-Sequencer-State-Transition-Control-Register--n---n---0---2?lang=en#reg_ext_trcseqevrn">TRCSEQEVR&lt;a&gt;</a>.B_SEL = n.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-64-TRCSEQEVR-n---Trace-Sequencer-State-Transition-Control-Register--n---n---0---2?lang=en#reg_ext_trcseqevrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-64-TRCSEQEVR-n---Trace-Sequencer-State-Transition-Control-Register--n---n---0---2?lang=en#reg_ext_trcseqevrn">TRCSEQEVR&lt;a&gt;</a>.B_TYPE == 1 and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-64-TRCSEQEVR-n---Trace-Sequencer-State-Transition-Control-Register--n---n---0---2?lang=en#reg_ext_trcseqevrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-64-TRCSEQEVR-n---Trace-Sequencer-State-Transition-Control-Register--n---n---0---2?lang=en#reg_ext_trcseqevrn">TRCSEQEVR&lt;a&gt;</a>.B_SEL = n/2.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-64-TRCSEQEVR-n---Trace-Sequencer-State-Transition-Control-Register--n---n---0---2?lang=en#reg_ext_trcseqevrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-64-TRCSEQEVR-n---Trace-Sequencer-State-Transition-Control-Register--n---n---0---2?lang=en#reg_ext_trcseqevrn">TRCSEQEVR&lt;a&gt;</a>.F_TYPE == 0 and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-64-TRCSEQEVR-n---Trace-Sequencer-State-Transition-Control-Register--n---n---0---2?lang=en#reg_ext_trcseqevrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-64-TRCSEQEVR-n---Trace-Sequencer-State-Transition-Control-Register--n---n---0---2?lang=en#reg_ext_trcseqevrn">TRCSEQEVR&lt;a&gt;</a>.F_SEL = n.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-64-TRCSEQEVR-n---Trace-Sequencer-State-Transition-Control-Register--n---n---0---2?lang=en#reg_ext_trcseqevrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-64-TRCSEQEVR-n---Trace-Sequencer-State-Transition-Control-Register--n---n---0---2?lang=en#reg_ext_trcseqevrn">TRCSEQEVR&lt;a&gt;</a>.F_TYPE == 1 and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-64-TRCSEQEVR-n---Trace-Sequencer-State-Transition-Control-Register--n---n---0---2?lang=en#reg_ext_trcseqevrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-64-TRCSEQEVR-n---Trace-Sequencer-State-Transition-Control-Register--n---n---0---2?lang=en#reg_ext_trcseqevrn">TRCSEQEVR&lt;a&gt;</a>.F_SEL = n/2.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-65-TRCSEQRSTEVR--Trace-Sequencer-Reset-Control-Register?lang=en#reg_ext_trcseqrstevr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-65-TRCSEQRSTEVR--Trace-Sequencer-Reset-Control-Register?lang=en#reg_ext_trcseqrstevr">TRCSEQRSTEVR</a>.RST_TYPE == 0 and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-65-TRCSEQRSTEVR--Trace-Sequencer-Reset-Control-Register?lang=en#reg_ext_trcseqrstevr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-65-TRCSEQRSTEVR--Trace-Sequencer-Reset-Control-Register?lang=en#reg_ext_trcseqrstevr">TRCSEQRSTEVR</a>.RST_SEL == n.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-65-TRCSEQRSTEVR--Trace-Sequencer-Reset-Control-Register?lang=en#reg_ext_trcseqrstevr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-65-TRCSEQRSTEVR--Trace-Sequencer-Reset-Control-Register?lang=en#reg_ext_trcseqrstevr">TRCSEQRSTEVR</a>.RST_TYPE == 1 and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-65-TRCSEQRSTEVR--Trace-Sequencer-Reset-Control-Register?lang=en#reg_ext_trcseqrstevr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-65-TRCSEQRSTEVR--Trace-Sequencer-Reset-Control-Register?lang=en#reg_ext_trcseqrstevr">TRCSEQRSTEVR</a>.RST_SEL == n/2.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-74-TRCTSCTLR--Trace-Timestamp-Control-Register?lang=en#reg_ext_trctsctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-74-TRCTSCTLR--Trace-Timestamp-Control-Register?lang=en#reg_ext_trctsctlr">TRCTSCTLR</a>.EVENT_TYPE == 0 and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-74-TRCTSCTLR--Trace-Timestamp-Control-Register?lang=en#reg_ext_trctsctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-74-TRCTSCTLR--Trace-Timestamp-Control-Register?lang=en#reg_ext_trctsctlr">TRCTSCTLR</a>.EVENT_SEL == n.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-74-TRCTSCTLR--Trace-Timestamp-Control-Register?lang=en#reg_ext_trctsctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-74-TRCTSCTLR--Trace-Timestamp-Control-Register?lang=en#reg_ext_trctsctlr">TRCTSCTLR</a>.EVENT_TYPE == 1 and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-74-TRCTSCTLR--Trace-Timestamp-Control-Register?lang=en#reg_ext_trctsctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-74-TRCTSCTLR--Trace-Timestamp-Control-Register?lang=en#reg_ext_trctsctlr">TRCTSCTLR</a>.EVENT_SEL == n/2.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-75-TRCVICTLR--Trace-ViewInst-Main-Control-Register?lang=en#reg_ext_trcvictlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-75-TRCVICTLR--Trace-ViewInst-Main-Control-Register?lang=en#reg_ext_trcvictlr">TRCVICTLR</a>.EVENT_TYPE == 0 and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-75-TRCVICTLR--Trace-ViewInst-Main-Control-Register?lang=en#reg_ext_trcvictlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-75-TRCVICTLR--Trace-ViewInst-Main-Control-Register?lang=en#reg_ext_trcvictlr">TRCVICTLR</a>.EVENT_SEL == n.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-75-TRCVICTLR--Trace-ViewInst-Main-Control-Register?lang=en#reg_ext_trcvictlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-75-TRCVICTLR--Trace-ViewInst-Main-Control-Register?lang=en#reg_ext_trcvictlr">TRCVICTLR</a>.EVENT_TYPE == 1 and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-75-TRCVICTLR--Trace-ViewInst-Main-Control-Register?lang=en#reg_ext_trcvictlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-75-TRCVICTLR--Trace-ViewInst-Main-Control-Register?lang=en#reg_ext_trcvictlr">TRCVICTLR</a>.EVENT_SEL == n/2.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

TRCRSCTLR\<n\> can be accessed through the external debug interface:

| **Component** | **Offset**         | **Instance**   |
|---------------|--------------------|----------------|
| ETE           | `0x200` + (4 \* n) | TRCRSCTLR\<n\> |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- When n \>= NUM_TRACE_RESOURCE_SELECTOR_PAIRS \* 2, accesses to this register are <span class="small">RES0</span>.
- Otherwise, accesses to this register are RW.

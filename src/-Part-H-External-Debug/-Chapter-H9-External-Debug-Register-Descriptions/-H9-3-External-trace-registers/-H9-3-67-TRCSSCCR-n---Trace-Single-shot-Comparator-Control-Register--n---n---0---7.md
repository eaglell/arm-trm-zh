##### ​H9.3.67
TRCSSCCR<n>, Trace Single-shot Comparator Control Register
<n>, n = 0 - 7

##### H9.3.67 TRCSSCCR\<n\>, Trace Single-shot Comparator Control Register \<n\>, n = 0 - 7

The TRCSSCCR\<n\> characteristics are:

Purpose  
Controls the corresponding Single-shot Comparator Control resource.

<!-- -->

Configuration  
External register TRCSSCCR\<n\> bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-58-TRCSSCCR-n---Trace-Single-shot-Comparator-Control-Register--n---n---0---7?lang=en#reg_aarch64_trcssccrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-58-TRCSSCCR-n---Trace-Single-shot-Comparator-Control-Register--n---n---0---7?lang=en#reg_aarch64_trcssccrn">TRCSSCCR&lt;n&gt;[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCSSCCR\<n\> are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCSSCCR\<n\> is a 32-bit register.

###### Field descriptions

<div id="ext_trcssccr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a3d3?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a3d3" />

</div>

<span id="field_ext_trcssccr_fieldset_0_reserved">Bits \[31:25\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcssccr_fieldset_0_rst">RST, bit \[24\]</span>  
Selects the Single-shot Comparator Control mode.

| **RST** | **Meaning**                                                |
|---------|------------------------------------------------------------|
| `'0'`   | The Single-shot Comparator Control is in single-shot mode. |
| `'1'`   | The Single-shot Comparator Control is in multi-shot mode.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_ext_trcssccr_fieldset_0_arcm">ARC\[\<m\>\], bit \[m+16\], for m = 7 to 0</span>  
Selects one or more Address Range Comparators for Single-shot control.

| **ARC\[\<m\>\]** | **Meaning**                                                                  |
|------------------|------------------------------------------------------------------------------|
| `'0'`            | The Address Range Comparator \<m\>, is not selected for Single-shot control. |
| `'1'`            | The Address Range Comparator \<m\>, is selected for Single-shot control.     |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR4.NUMACPAIRS), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<!-- -->

<span id="field_ext_trcssccr_fieldset_0_sacm">SAC\[\<m\>\], bit \[m\], for m = 15 to 0</span>  
Selects one or more Single Address Comparators for Single-shot control.

| **SAC\[\<m\>\]** | **Meaning**                                                                   |
|------------------|-------------------------------------------------------------------------------|
| `'0'`            | The Single Address Comparator \<m\>, is not selected for Single-shot control. |
| `'1'`            | The Single Address Comparator \<m\>, is selected for Single-shot control.     |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR4.NUMACPAIRS) \* 2, access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

###### Accessing TRCSSCCR\<n\>

Must be programmed if any <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.GROUP == `'0011'` and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.SINGLE_SHOT\[n\] == 1.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

TRCSSCCR\<n\> can be accessed through the external debug interface:

| **Component** | **Offset**         | **Instance**  |
|---------------|--------------------|---------------|
| ETE           | `0x280` + (4 \* n) | TRCSSCCR\<n\> |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- When n \>= NUM_TRACE_SINGLE_SHOT_COMPARATOR_CONTROLS, accesses to this register are <span class="small">RES0</span>.
- Otherwise, accesses to this register are RW.

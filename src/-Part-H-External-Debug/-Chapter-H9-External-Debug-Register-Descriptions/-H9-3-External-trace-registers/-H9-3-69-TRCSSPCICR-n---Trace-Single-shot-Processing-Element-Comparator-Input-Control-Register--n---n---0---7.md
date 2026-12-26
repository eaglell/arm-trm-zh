##### ​H9.3.69
TRCSSPCICR<n>, Trace Single-shot Processing Element
Comparator Input Control Register <n>, n = 0 - 7

##### H9.3.69 TRCSSPCICR\<n\>, Trace Single-shot Processing Element Comparator Input Control Register \<n\>, n = 0 - 7

The TRCSSPCICR\<n\> characteristics are:

Purpose  
Returns the status of the corresponding Single-shot Comparator Control.

<!-- -->

Configuration  
External register TRCSSPCICR\<n\> bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-60-TRCSSPCICR-n---Trace-Single-shot-Processing-Element-Comparator-Input-Control-Register--n---n---0---7?lang=en#reg_aarch64_trcsspcicrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-60-TRCSSPCICR-n---Trace-Single-shot-Processing-Element-Comparator-Input-Control-Register--n---n---0---7?lang=en#reg_aarch64_trcsspcicrn">TRCSSPCICR&lt;n&gt;[31:0]</a>.

This register is present only when FEAT_ETE is implemented, FEAT_TRC_EXT is implemented, and UInt(TRCIDR4.NUMPC) \> 0. Otherwise, direct accesses to TRCSSPCICR\<n\> are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCSSPCICR\<n\> is a 32-bit register.

###### Field descriptions

<div id="ext_trcsspcicr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a243?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a243" />

</div>

<span id="field_ext_trcsspcicr_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcsspcicr_fieldset_0_pcm">PC\[\<m\>\], bit \[m\], for m = 7 to 0</span>  
Selects one or more PE Comparator Inputs for Single-shot control.

| **PC\[\<m\>\]** | **Meaning**                                                                       |
|-----------------|-----------------------------------------------------------------------------------|
| `'0'`           | The single PE Comparator Input \<m\>, is not selected as for Single-shot control. |
| `'1'`           | The single PE Comparator Input \<m\>, is selected as for Single-shot control.     |

This bit is <span class="small">RES0</span> if m \>= <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-37-TRCIDR4--Trace-ID-Register-4?lang=en#reg_ext_trcidr4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-37-TRCIDR4--Trace-ID-Register-4?lang=en#reg_ext_trcidr4">TRCIDR4</a>.NUMPC.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When m \>= UInt(TRCIDR4.NUMPC), access to this field is <span class="small">RES0</span>.

###### Accessing TRCSSPCICR\<n\>

Must be programmed if implemented and any <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.GROUP == `'0011'` and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.SINGLE_SHOT\[n\] == 1.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

Reads from this register might return an <span class="small">UNKNOWN</span> value if the trace unit is not in either of the Idle or Stable states.

TRCSSPCICR\<n\> can be accessed through the external debug interface:

| **Component** | **Offset**         | **Instance**    |
|---------------|--------------------|-----------------|
| ETE           | `0x2C0` + (4 \* n) | TRCSSPCICR\<n\> |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- When n \>= NUM_TRACE_SINGLE_SHOT_COMPARATOR_CONTROLS, accesses to this register are <span class="small">RES0</span>.
- When TRCSSCSR\<n\>.PC != `'1'`, accesses to this register are <span class="small">RES0</span>.
- Otherwise, accesses to this register are RW.

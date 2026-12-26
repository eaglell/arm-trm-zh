##### ​H9.3.81
TRCVMIDCVR<n>, Trace Virtual Context Identifier Comparator
Value Register <n>, n = 0 - 7

##### H9.3.81 TRCVMIDCVR\<n\>, Trace Virtual Context Identifier Comparator Value Register \<n\>, n = 0 - 7

The TRCVMIDCVR\<n\> characteristics are:

Purpose  
Contains the Virtual Context Identifier Comparator value.

<!-- -->

Configuration  
External register TRCVMIDCVR\<n\> bits \[63:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-72-TRCVMIDCVR-n---Trace-Virtual-Context-Identifier-Comparator-Value-Register--n---n---0---7?lang=en#reg_aarch64_trcvmidcvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-72-TRCVMIDCVR-n---Trace-Virtual-Context-Identifier-Comparator-Value-Register--n---n---0---7?lang=en#reg_aarch64_trcvmidcvrn">TRCVMIDCVR&lt;n&gt;[63:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCVMIDCVR\<n\> are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCVMIDCVR\<n\> is a 64-bit register.

###### Field descriptions

<div id="ext_trcvmidcvr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b105?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b105" />

</div>

<span id="field_ext_trcvmidcvr_fieldset_0_value">VALUE, bits \[63:0\]</span>  
Virtual context identifier value. The width of this field is indicated by <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-35-TRCIDR2--Trace-ID-Register-2?lang=en#reg_ext_trcidr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-35-TRCIDR2--Trace-ID-Register-2?lang=en#reg_ext_trcidr2">TRCIDR2</a>.VMIDSIZE. Unimplemented bits are <span class="small">RES0</span>. After a PE Reset, the trace unit assumes that the Virtual context identifier is zero until the PE updates the Virtual context identifier .

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing TRCVMIDCVR\<n\>

Must be programmed if any of the following are true:

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.GROUP == `'0111'` and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.VMID\[n\] == 1.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-1-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_ext_trcacatrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-1-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_ext_trcacatrn">TRCACATR&lt;a&gt;</a>.CONTEXTTYPE == `'10'` or `'11'` and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-1-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_ext_trcacatrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-1-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_ext_trcacatrn">TRCACATR&lt;a&gt;</a>.CONTEXT == n.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

TRCVMIDCVR\<n\> can be accessed through the external debug interface:

| **Component** | **Offset**         | **Instance**    |
|---------------|--------------------|-----------------|
| ETE           | `0x640` + (8 \* n) | TRCVMIDCVR\<n\> |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- When n \>= NUM_TRACE_VIRTUAL_CONTEXT_IDENTIFIER_COMPARATORS, accesses to this register are <span class="small">RES0</span>.
- Otherwise, accesses to this register are RW.

##### ​H9.3.9
TRCCIDCVR<n>, Trace Context Identifier Comparator Value
Registers <n>, n = 0 - 7

##### H9.3.9 TRCCIDCVR\<n\>, Trace Context Identifier Comparator Value Registers \<n\>, n = 0 - 7

The TRCCIDCVR\<n\> characteristics are:

Purpose  
Contains a Context identifier value.

<!-- -->

Configuration  
External register TRCCIDCVR\<n\> bits \[63:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-19-TRCCIDCVR-n---Trace-Context-Identifier-Comparator-Value-Registers--n---n---0---7?lang=en#reg_aarch64_trccidcvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-19-TRCCIDCVR-n---Trace-Context-Identifier-Comparator-Value-Registers--n---n---0---7?lang=en#reg_aarch64_trccidcvrn">TRCCIDCVR&lt;n&gt;[63:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCCIDCVR\<n\> are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCCIDCVR\<n\> is a 64-bit register.

###### Field descriptions

<div id="ext_trccidcvr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a1b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a1b" />

</div>

<span id="field_ext_trccidcvr_fieldset_0_value">VALUE, bits \[63:0\]</span>  
Context identifier value. The width of this field is indicated by <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-35-TRCIDR2--Trace-ID-Register-2?lang=en#reg_ext_trcidr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-35-TRCIDR2--Trace-ID-Register-2?lang=en#reg_ext_trcidr2">TRCIDR2</a>.CIDSIZE. Unimplemented bits are <span class="small">RES0</span>. After a PE Reset, the trace unit assumes that the Context identifier is zero until the PE updates the Context identifier.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing TRCCIDCVR\<n\>

Must be programmed if any of the following are true:

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.GROUP == `'0110'` and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.CID\[n\] == 1.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-1-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_ext_trcacatrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-1-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_ext_trcacatrn">TRCACATR&lt;a&gt;</a>.CONTEXTTYPE == `'01'` or `'11'` and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-1-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_ext_trcacatrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-1-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_ext_trcacatrn">TRCACATR&lt;a&gt;</a>.CONTEXT == n.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

TRCCIDCVR\<n\> can be accessed through the external debug interface:

| **Component** | **Offset**         | **Instance**   |
|---------------|--------------------|----------------|
| ETE           | `0x600` + (8 \* n) | TRCCIDCVR\<n\> |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- When n \>= NUM_TRACE_CONTEXT_IDENTIFIER_COMPARATORS, accesses to this register are <span class="small">RES0</span>.
- Otherwise, accesses to this register are RW.

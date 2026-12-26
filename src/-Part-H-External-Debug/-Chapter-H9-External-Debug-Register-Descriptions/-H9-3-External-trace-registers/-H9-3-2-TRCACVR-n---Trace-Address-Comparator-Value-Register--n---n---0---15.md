##### ​H9.3.2
TRCACVR<n>, Trace Address Comparator Value Register
<n>, n = 0 - 15

##### H9.3.2 TRCACVR\<n\>, Trace Address Comparator Value Register \<n\>, n = 0 - 15

The TRCACVR\<n\> characteristics are:

Purpose  
Contains the address value.

<!-- -->

Configuration  
External register TRCACVR\<n\> bits \[63:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-12-TRCACVR-n---Trace-Address-Comparator-Value-Register--n---n---0---15?lang=en#reg_aarch64_trcacvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-12-TRCACVR-n---Trace-Address-Comparator-Value-Register--n---n---0---15?lang=en#reg_aarch64_trcacvrn">TRCACVR&lt;n&gt;[63:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCACVR\<n\> are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCACVR\<n\> is a 64-bit register.

###### Field descriptions

<div id="ext_trcacvr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8abee?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8abee" />

</div>

<span id="field_ext_trcacvr_fieldset_0_address">ADDRESS, bits \[63:0\]</span>  
Address Value.

The Address Comparators can support implementations that use multiple address widths. When the trace unit compares the ADDRESS field with an address that has a width less than this field, then the address must be zero-extended to the ADDRESS field width. The trace unit then compares all implemented bits. For example, in a system that supports both 32-bit and 64-bit addresses, when the PE is in AArch32 state the comparator must zero-extend the 32-bit address and compare against the full 64 bits that are stored in TRCACVR\<n\>.ADDRESS. This requires that the trace analyzer always programs all implemented bits of TRCACVR\<n\>.ADDRESS.

The result of writing a value other than all zeros or all ones to ADDRESS at bits\[63:P\] is an <span class="small">UNKNOWN</span> value, where P is defined as:

- 56, when FEAT_LVA3 is implemented.
- 52, when FEAT_LVA is implemented.
- 48, otherwise.

The result of writing a value of all zeros or all ones to ADDRESS at bits\[63:P\] is the written value, and a read of the register returns the written value.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing TRCACVR\<n\>

Must be programmed if any of the following are true:

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-5-TRCBBCTLR--Trace-Branch-Broadcast-Control-Register?lang=en#reg_ext_trcbbctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-5-TRCBBCTLR--Trace-Branch-Broadcast-Control-Register?lang=en#reg_ext_trcbbctlr">TRCBBCTLR</a>.RANGE\[n/2\] == 1.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.GROUP == `'0100'` and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.SAC\[n\] == 1.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.GROUP == `'0101'` and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.ARC\[n/2\] == 1.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-76-TRCVIIECTLR--Trace-ViewInst-Include-Exclude-Control-Register?lang=en#reg_ext_trcviiectlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-76-TRCVIIECTLR--Trace-ViewInst-Include-Exclude-Control-Register?lang=en#reg_ext_trcviiectlr">TRCVIIECTLR</a>.EXCLUDE\[n/2\] == 1.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-76-TRCVIIECTLR--Trace-ViewInst-Include-Exclude-Control-Register?lang=en#reg_ext_trcviiectlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-76-TRCVIIECTLR--Trace-ViewInst-Include-Exclude-Control-Register?lang=en#reg_ext_trcviiectlr">TRCVIIECTLR</a>.INCLUDE\[n/2\] == 1.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-78-TRCVISSCTLR--Trace-ViewInst-Start-Stop-Control-Register?lang=en#reg_ext_trcvissctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-78-TRCVISSCTLR--Trace-ViewInst-Start-Stop-Control-Register?lang=en#reg_ext_trcvissctlr">TRCVISSCTLR</a>.START\[n\] == 1.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-78-TRCVISSCTLR--Trace-ViewInst-Start-Stop-Control-Register?lang=en#reg_ext_trcvissctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-78-TRCVISSCTLR--Trace-ViewInst-Start-Stop-Control-Register?lang=en#reg_ext_trcvissctlr">TRCVISSCTLR</a>.STOP\[n\] == 1.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-67-TRCSSCCR-n---Trace-Single-shot-Comparator-Control-Register--n---n---0---7?lang=en#reg_ext_trcssccrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-67-TRCSSCCR-n---Trace-Single-shot-Comparator-Control-Register--n---n---0---7?lang=en#reg_ext_trcssccrn">TRCSSCCR&lt;a&gt;</a>.ARC\[n/2\] == 1.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-67-TRCSSCCR-n---Trace-Single-shot-Comparator-Control-Register--n---n---0---7?lang=en#reg_ext_trcssccrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-67-TRCSSCCR-n---Trace-Single-shot-Comparator-Control-Register--n---n---0---7?lang=en#reg_ext_trcssccrn">TRCSSCCR&lt;a&gt;</a>.SAC\[n\] == 1.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-61-TRCQCTLR--Trace-Q-Element-Control-Register?lang=en#reg_ext_trcqctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-61-TRCQCTLR--Trace-Q-Element-Control-Register?lang=en#reg_ext_trcqctlr">TRCQCTLR</a>.RANGE\[n/2\] == 1.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

TRCACVR\<n\> can be accessed through the external debug interface:

| **Component** | **Offset**         | **Instance** |
|---------------|--------------------|--------------|
| ETE           | `0x400` + (8 \* n) | TRCACVR\<n\> |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- When n \>= NUM_TRACE_ADDRESS_COMPARATOR_PAIRS \* 2, accesses to this register are <span class="small">RES0</span>.
- Otherwise, accesses to this register are RW.

##### ​H9.3.7
TRCCIDCCTLR0, Trace Context Identifier Comparator Control
Register 0

##### H9.3.7 TRCCIDCCTLR0, Trace Context Identifier Comparator Control Register 0

The TRCCIDCCTLR0 characteristics are:

Purpose  
Contains Context identifier mask values for the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-9-TRCCIDCVR-n---Trace-Context-Identifier-Comparator-Value-Registers--n---n---0---7?lang=en#reg_ext_trccidcvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-9-TRCCIDCVR-n---Trace-Context-Identifier-Comparator-Value-Registers--n---n---0---7?lang=en#reg_ext_trccidcvrn">TRCCIDCVR&lt;n&gt;</a> registers, for n = 0 to 3.

<!-- -->

Configuration  
External register TRCCIDCCTLR0 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-17-TRCCIDCCTLR0--Trace-Context-Identifier-Comparator-Control-Register-0?lang=en#reg_aarch64_trccidcctlr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-17-TRCCIDCCTLR0--Trace-Context-Identifier-Comparator-Control-Register-0?lang=en#reg_aarch64_trccidcctlr0">TRCCIDCCTLR0[31:0]</a>.

This register is present only when FEAT_ETE is implemented, FEAT_TRC_EXT is implemented, UInt(TRCIDR4.NUMCIDC) \> `0x0`, and UInt(TRCIDR2.CIDSIZE) \> 0. Otherwise, direct accesses to TRCCIDCCTLR0 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCCIDCCTLR0 is a 32-bit register.

###### Field descriptions

<div id="ext_trccidcctlr0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a520?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a520" />

</div>

<span id="fieldset_ext_trccidcctlr0_fieldset_0_comp3m">COMP3\[\<m\>\], bit \[m+24\], for m = 7 to 0</span>  
<span id="field_ext_trccidcctlr0_fieldset_0_comp3m_comp3m">When UInt(TRCIDR4.NUMCIDC) \> 3:</span>  
TRCCIDCVR3 mask control. Specifies the mask value that the trace unit applies to TRCCIDCVR3. Each bit in this field corresponds to a byte in TRCCIDCVR3.

| **COMP3\[\<m\>\]** | **Meaning**                                                                                             |
|--------------------|---------------------------------------------------------------------------------------------------------|
| `'0'`              | The trace unit includes TRCCIDCVR3\[(m×8+7):(m×8)\] when it performs the Context identifier comparison. |
| `'1'`              | The trace unit ignores TRCCIDCVR3\[(m×8+7):(m×8)\] when it performs the Context identifier comparison.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR2.CIDSIZE), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<span id="field_ext_trccidcctlr0_fieldset_0_comp3m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trccidcctlr0_fieldset_0_comp2m">COMP2\[\<m\>\], bit \[m+16\], for m = 7 to 0</span>  
<span id="field_ext_trccidcctlr0_fieldset_0_comp2m_comp2m">When UInt(TRCIDR4.NUMCIDC) \> 2:</span>  
TRCCIDCVR2 mask control. Specifies the mask value that the trace unit applies to TRCCIDCVR2. Each bit in this field corresponds to a byte in TRCCIDCVR2.

| **COMP2\[\<m\>\]** | **Meaning**                                                                                             |
|--------------------|---------------------------------------------------------------------------------------------------------|
| `'0'`              | The trace unit includes TRCCIDCVR2\[(m×8+7):(m×8)\] when it performs the Context identifier comparison. |
| `'1'`              | The trace unit ignores TRCCIDCVR2\[(m×8+7):(m×8)\] when it performs the Context identifier comparison.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR2.CIDSIZE), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<span id="field_ext_trccidcctlr0_fieldset_0_comp2m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trccidcctlr0_fieldset_0_comp1m">COMP1\[\<m\>\], bit \[m+8\], for m = 7 to 0</span>  
<span id="field_ext_trccidcctlr0_fieldset_0_comp1m_comp1m">When UInt(TRCIDR4.NUMCIDC) \> 1:</span>  
TRCCIDCVR1 mask control. Specifies the mask value that the trace unit applies to TRCCIDCVR1. Each bit in this field corresponds to a byte in TRCCIDCVR1.

| **COMP1\[\<m\>\]** | **Meaning**                                                                                             |
|--------------------|---------------------------------------------------------------------------------------------------------|
| `'0'`              | The trace unit includes TRCCIDCVR1\[(m×8+7):(m×8)\] when it performs the Context identifier comparison. |
| `'1'`              | The trace unit ignores TRCCIDCVR1\[(m×8+7):(m×8)\] when it performs the Context identifier comparison.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR2.CIDSIZE), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<span id="field_ext_trccidcctlr0_fieldset_0_comp1m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trccidcctlr0_fieldset_0_comp0m">COMP0\[\<m\>\], bit \[m\], for m = 7 to 0</span>  
<span id="field_ext_trccidcctlr0_fieldset_0_comp0m_comp0m">When UInt(TRCIDR4.NUMCIDC) \> 0:</span>  
TRCCIDCVR0 mask control. Specifies the mask value that the trace unit applies to TRCCIDCVR0. Each bit in this field corresponds to a byte in TRCCIDCVR0.

| **COMP0\[\<m\>\]** | **Meaning**                                                                                             |
|--------------------|---------------------------------------------------------------------------------------------------------|
| `'0'`              | The trace unit includes TRCCIDCVR0\[(m×8+7):(m×8)\] when it performs the Context identifier comparison. |
| `'1'`              | The trace unit ignores TRCCIDCVR0\[(m×8+7):(m×8)\] when it performs the Context identifier comparison.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR2.CIDSIZE), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<span id="field_ext_trccidcctlr0_fieldset_0_comp0m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TRCCIDCCTLR0

If software uses the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-9-TRCCIDCVR-n---Trace-Context-Identifier-Comparator-Value-Registers--n---n---0---7?lang=en#reg_ext_trccidcvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-9-TRCCIDCVR-n---Trace-Context-Identifier-Comparator-Value-Registers--n---n---0---7?lang=en#reg_ext_trccidcvrn">TRCCIDCVR&lt;n&gt;</a> registers, for n = 0 to 3, then it must program this register.

If software sets a mask bit to 1 then it must program the relevant byte in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-9-TRCCIDCVR-n---Trace-Context-Identifier-Comparator-Value-Registers--n---n---0---7?lang=en#reg_ext_trccidcvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-9-TRCCIDCVR-n---Trace-Context-Identifier-Comparator-Value-Registers--n---n---0---7?lang=en#reg_ext_trccidcvrn">TRCCIDCVR&lt;n&gt;</a> to `0x00`.

If any bit is 1 and the relevant byte in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-9-TRCCIDCVR-n---Trace-Context-Identifier-Comparator-Value-Registers--n---n---0---7?lang=en#reg_ext_trccidcvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-9-TRCCIDCVR-n---Trace-Context-Identifier-Comparator-Value-Registers--n---n---0---7?lang=en#reg_ext_trccidcvrn">TRCCIDCVR&lt;n&gt;</a> is not `0x00`, the behavior of the Context Identifier Comparator is <span class="small">CONSTRAINED UNPREDICTABLE</span>. In this scenario the comparator might match unexpectedly or might not match.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

TRCCIDCCTLR0 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x680`    | TRCCIDCCTLR0 |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.

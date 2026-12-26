##### ​H9.3.8
TRCCIDCCTLR1, Trace Context Identifier Comparator Control
Register 1

##### H9.3.8 TRCCIDCCTLR1, Trace Context Identifier Comparator Control Register 1

The TRCCIDCCTLR1 characteristics are:

Purpose  
Contains Context identifier mask values for the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-9-TRCCIDCVR-n---Trace-Context-Identifier-Comparator-Value-Registers--n---n---0---7?lang=en#reg_ext_trccidcvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-9-TRCCIDCVR-n---Trace-Context-Identifier-Comparator-Value-Registers--n---n---0---7?lang=en#reg_ext_trccidcvrn">TRCCIDCVR&lt;n&gt;</a> registers, for n = 4 to 7.

<!-- -->

Configuration  
External register TRCCIDCCTLR1 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-18-TRCCIDCCTLR1--Trace-Context-Identifier-Comparator-Control-Register-1?lang=en#reg_aarch64_trccidcctlr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-18-TRCCIDCCTLR1--Trace-Context-Identifier-Comparator-Control-Register-1?lang=en#reg_aarch64_trccidcctlr1">TRCCIDCCTLR1[31:0]</a>.

This register is present only when FEAT_ETE is implemented, FEAT_TRC_EXT is implemented, UInt(TRCIDR4.NUMCIDC) \> `0x4`, and UInt(TRCIDR2.CIDSIZE) \> 0. Otherwise, direct accesses to TRCCIDCCTLR1 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCCIDCCTLR1 is a 32-bit register.

###### Field descriptions

<div id="ext_trccidcctlr1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a796?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a796" />

</div>

<span id="fieldset_ext_trccidcctlr1_fieldset_0_comp7m">COMP7\[\<m\>\], bit \[m+24\], for m = 7 to 0</span>  
<span id="field_ext_trccidcctlr1_fieldset_0_comp7m_comp7m">When UInt(TRCIDR4.NUMCIDC) \> 7:</span>  
TRCCIDCVR7 mask control. Specifies the mask value that the trace unit applies to TRCCIDCVR7. Each bit in this field corresponds to a byte in TRCCIDCVR7.

| **COMP7\[\<m\>\]** | **Meaning**                                                                                             |
|--------------------|---------------------------------------------------------------------------------------------------------|
| `'0'`              | The trace unit includes TRCCIDCVR7\[(m×8+7):(m×8)\] when it performs the Context identifier comparison. |
| `'1'`              | The trace unit ignores TRCCIDCVR7\[(m×8+7):(m×8)\] when it performs the Context identifier comparison.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR2.CIDSIZE), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<span id="field_ext_trccidcctlr1_fieldset_0_comp7m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trccidcctlr1_fieldset_0_comp6m">COMP6\[\<m\>\], bit \[m+16\], for m = 7 to 0</span>  
<span id="field_ext_trccidcctlr1_fieldset_0_comp6m_comp6m">When UInt(TRCIDR4.NUMCIDC) \> 6:</span>  
TRCCIDCVR6 mask control. Specifies the mask value that the trace unit applies to TRCCIDCVR6. Each bit in this field corresponds to a byte in TRCCIDCVR6.

| **COMP6\[\<m\>\]** | **Meaning**                                                                                             |
|--------------------|---------------------------------------------------------------------------------------------------------|
| `'0'`              | The trace unit includes TRCCIDCVR6\[(m×8+7):(m×8)\] when it performs the Context identifier comparison. |
| `'1'`              | The trace unit ignores TRCCIDCVR6\[(m×8+7):(m×8)\] when it performs the Context identifier comparison.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR2.CIDSIZE), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<span id="field_ext_trccidcctlr1_fieldset_0_comp6m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trccidcctlr1_fieldset_0_comp5m">COMP5\[\<m\>\], bit \[m+8\], for m = 7 to 0</span>  
<span id="field_ext_trccidcctlr1_fieldset_0_comp5m_comp5m">When UInt(TRCIDR4.NUMCIDC) \> 5:</span>  
TRCCIDCVR5 mask control. Specifies the mask value that the trace unit applies to TRCCIDCVR5. Each bit in this field corresponds to a byte in TRCCIDCVR5.

| **COMP5\[\<m\>\]** | **Meaning**                                                                                             |
|--------------------|---------------------------------------------------------------------------------------------------------|
| `'0'`              | The trace unit includes TRCCIDCVR5\[(m×8+7):(m×8)\] when it performs the Context identifier comparison. |
| `'1'`              | The trace unit ignores TRCCIDCVR5\[(m×8+7):(m×8)\] when it performs the Context identifier comparison.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR2.CIDSIZE), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<span id="field_ext_trccidcctlr1_fieldset_0_comp5m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trccidcctlr1_fieldset_0_comp4m">COMP4\[\<m\>\], bit \[m\], for m = 7 to 0</span>  
<span id="field_ext_trccidcctlr1_fieldset_0_comp4m_comp4m">When UInt(TRCIDR4.NUMCIDC) \> 4:</span>  
TRCCIDCVR4 mask control. Specifies the mask value that the trace unit applies to TRCCIDCVR4. Each bit in this field corresponds to a byte in TRCCIDCVR4.

| **COMP4\[\<m\>\]** | **Meaning**                                                                                             |
|--------------------|---------------------------------------------------------------------------------------------------------|
| `'0'`              | The trace unit includes TRCCIDCVR4\[(m×8+7):(m×8)\] when it performs the Context identifier comparison. |
| `'1'`              | The trace unit ignores TRCCIDCVR4\[(m×8+7):(m×8)\] when it performs the Context identifier comparison.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR2.CIDSIZE), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<span id="field_ext_trccidcctlr1_fieldset_0_comp4m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TRCCIDCCTLR1

If software uses the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-9-TRCCIDCVR-n---Trace-Context-Identifier-Comparator-Value-Registers--n---n---0---7?lang=en#reg_ext_trccidcvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-9-TRCCIDCVR-n---Trace-Context-Identifier-Comparator-Value-Registers--n---n---0---7?lang=en#reg_ext_trccidcvrn">TRCCIDCVR&lt;n&gt;</a> registers, for n = 4 to 7, then it must program this register.

If software sets a mask bit to 1 then it must program the relevant byte in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-9-TRCCIDCVR-n---Trace-Context-Identifier-Comparator-Value-Registers--n---n---0---7?lang=en#reg_ext_trccidcvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-9-TRCCIDCVR-n---Trace-Context-Identifier-Comparator-Value-Registers--n---n---0---7?lang=en#reg_ext_trccidcvrn">TRCCIDCVR&lt;n&gt;</a> to `0x00`.

If any bit is 1 and the relevant byte in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-9-TRCCIDCVR-n---Trace-Context-Identifier-Comparator-Value-Registers--n---n---0---7?lang=en#reg_ext_trccidcvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-9-TRCCIDCVR-n---Trace-Context-Identifier-Comparator-Value-Registers--n---n---0---7?lang=en#reg_ext_trccidcvrn">TRCCIDCVR&lt;n&gt;</a> is not `0x00`, the behavior of the Context Identifier Comparator is <span class="small">CONSTRAINED UNPREDICTABLE</span>. In this scenario the comparator might match unexpectedly or might not match.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

TRCCIDCCTLR1 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x684`    | TRCCIDCCTLR1 |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.

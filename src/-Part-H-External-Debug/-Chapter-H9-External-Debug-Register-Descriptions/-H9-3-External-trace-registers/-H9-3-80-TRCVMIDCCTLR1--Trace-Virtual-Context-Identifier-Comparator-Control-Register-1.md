##### ​H9.3.80
TRCVMIDCCTLR1, Trace Virtual Context Identifier Comparator
Control Register 1

##### H9.3.80 TRCVMIDCCTLR1, Trace Virtual Context Identifier Comparator Control Register 1

The TRCVMIDCCTLR1 characteristics are:

Purpose  
Virtual Context Identifier Comparator mask values for the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-81-TRCVMIDCVR-n---Trace-Virtual-Context-Identifier-Comparator-Value-Register--n---n---0---7?lang=en#reg_ext_trcvmidcvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-81-TRCVMIDCVR-n---Trace-Virtual-Context-Identifier-Comparator-Value-Register--n---n---0---7?lang=en#reg_ext_trcvmidcvrn">TRCVMIDCVR&lt;n&gt;</a> registers, where n=4-7.

<!-- -->

Configuration  
External register TRCVMIDCCTLR1 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-71-TRCVMIDCCTLR1--Trace-Virtual-Context-Identifier-Comparator-Control-Register-1?lang=en#reg_aarch64_trcvmidcctlr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-71-TRCVMIDCCTLR1--Trace-Virtual-Context-Identifier-Comparator-Control-Register-1?lang=en#reg_aarch64_trcvmidcctlr1">TRCVMIDCCTLR1[31:0]</a>.

This register is present only when FEAT_ETE is implemented, FEAT_TRC_EXT is implemented, UInt(TRCIDR4.NUMVMIDC) \> `0x4`, and UInt(TRCIDR2.VMIDSIZE) \> 0. Otherwise, direct accesses to TRCVMIDCCTLR1 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCVMIDCCTLR1 is a 32-bit register.

###### Field descriptions

<div id="ext_trcvmidcctlr1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed89899?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed89899" />

</div>

<span id="fieldset_ext_trcvmidcctlr1_fieldset_0_comp7m">COMP7\[\<m\>\], bit \[m+24\], for m = 7 to 0</span>  
<span id="field_ext_trcvmidcctlr1_fieldset_0_comp7m_comp7m">When UInt(TRCIDR4.NUMVMIDC) \> 7:</span>  
TRCVMIDCVR7 mask control. Specifies the mask value that the trace unit applies to TRCVMIDCVR7. Each bit in this field corresponds to a byte in TRCVMIDCVR7.

| **COMP7\[\<m\>\]** | **Meaning**                                                                                                      |
|--------------------|------------------------------------------------------------------------------------------------------------------|
| `'0'`              | The trace unit includes TRCVMIDCVR7\[(m×8+7):(m×8)\] when it performs the Virtual context identifier comparison. |
| `'1'`              | The trace unit ignores TRCVMIDCVR7\[(m×8+7):(m×8)\] when it performs the Virtual context identifier comparison.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR2.VMIDSIZE), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<span id="field_ext_trcvmidcctlr1_fieldset_0_comp7m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trcvmidcctlr1_fieldset_0_comp6m">COMP6\[\<m\>\], bit \[m+16\], for m = 7 to 0</span>  
<span id="field_ext_trcvmidcctlr1_fieldset_0_comp6m_comp6m">When UInt(TRCIDR4.NUMVMIDC) \> 6:</span>  
TRCVMIDCVR6 mask control. Specifies the mask value that the trace unit applies to TRCVMIDCVR6. Each bit in this field corresponds to a byte in TRCVMIDCVR6.

| **COMP6\[\<m\>\]** | **Meaning**                                                                                                      |
|--------------------|------------------------------------------------------------------------------------------------------------------|
| `'0'`              | The trace unit includes TRCVMIDCVR6\[(m×8+7):(m×8)\] when it performs the Virtual context identifier comparison. |
| `'1'`              | The trace unit ignores TRCVMIDCVR6\[(m×8+7):(m×8)\] when it performs the Virtual context identifier comparison.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR2.VMIDSIZE), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<span id="field_ext_trcvmidcctlr1_fieldset_0_comp6m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trcvmidcctlr1_fieldset_0_comp5m">COMP5\[\<m\>\], bit \[m+8\], for m = 7 to 0</span>  
<span id="field_ext_trcvmidcctlr1_fieldset_0_comp5m_comp5m">When UInt(TRCIDR4.NUMVMIDC) \> 5:</span>  
TRCVMIDCVR5 mask control. Specifies the mask value that the trace unit applies to TRCVMIDCVR5. Each bit in this field corresponds to a byte in TRCVMIDCVR5.

| **COMP5\[\<m\>\]** | **Meaning**                                                                                                      |
|--------------------|------------------------------------------------------------------------------------------------------------------|
| `'0'`              | The trace unit includes TRCVMIDCVR5\[(m×8+7):(m×8)\] when it performs the Virtual context identifier comparison. |
| `'1'`              | The trace unit ignores TRCVMIDCVR5\[(m×8+7):(m×8)\] when it performs the Virtual context identifier comparison.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR2.VMIDSIZE), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<span id="field_ext_trcvmidcctlr1_fieldset_0_comp5m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trcvmidcctlr1_fieldset_0_comp4m">COMP4\[\<m\>\], bit \[m\], for m = 7 to 0</span>  
<span id="field_ext_trcvmidcctlr1_fieldset_0_comp4m_comp4m">When UInt(TRCIDR4.NUMVMIDC) \> 4:</span>  
TRCVMIDCVR4 mask control. Specifies the mask value that the trace unit applies to TRCVMIDCVR4. Each bit in this field corresponds to a byte in TRCVMIDCVR4.

| **COMP4\[\<m\>\]** | **Meaning**                                                                                                      |
|--------------------|------------------------------------------------------------------------------------------------------------------|
| `'0'`              | The trace unit includes TRCVMIDCVR4\[(m×8+7):(m×8)\] when it performs the Virtual context identifier comparison. |
| `'1'`              | The trace unit ignores TRCVMIDCVR4\[(m×8+7):(m×8)\] when it performs the Virtual context identifier comparison.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR2.VMIDSIZE), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<span id="field_ext_trcvmidcctlr1_fieldset_0_comp4m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TRCVMIDCCTLR1

If software uses the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-81-TRCVMIDCVR-n---Trace-Virtual-Context-Identifier-Comparator-Value-Register--n---n---0---7?lang=en#reg_ext_trcvmidcvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-81-TRCVMIDCVR-n---Trace-Virtual-Context-Identifier-Comparator-Value-Register--n---n---0---7?lang=en#reg_ext_trcvmidcvrn">TRCVMIDCVR&lt;n&gt;</a> registers, where n=4-7, then it must program this register.

If software sets a mask bit to 1 then it must program the relevant byte in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-81-TRCVMIDCVR-n---Trace-Virtual-Context-Identifier-Comparator-Value-Register--n---n---0---7?lang=en#reg_ext_trcvmidcvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-81-TRCVMIDCVR-n---Trace-Virtual-Context-Identifier-Comparator-Value-Register--n---n---0---7?lang=en#reg_ext_trcvmidcvrn">TRCVMIDCVR&lt;n&gt;</a> to `0x00`.

If any bit is 1 and the relevant byte in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-81-TRCVMIDCVR-n---Trace-Virtual-Context-Identifier-Comparator-Value-Register--n---n---0---7?lang=en#reg_ext_trcvmidcvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-81-TRCVMIDCVR-n---Trace-Virtual-Context-Identifier-Comparator-Value-Register--n---n---0---7?lang=en#reg_ext_trcvmidcvrn">TRCVMIDCVR&lt;n&gt;</a> is not `0x00`, the behavior of the Virtual Context Identifier Comparator is <span class="small">CONSTRAINED UNPREDICTABLE</span>. In this scenario the comparator might match unexpectedly or might not match.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

TRCVMIDCCTLR1 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance**  |
|---------------|------------|---------------|
| ETE           | `0x68C`    | TRCVMIDCCTLR1 |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.

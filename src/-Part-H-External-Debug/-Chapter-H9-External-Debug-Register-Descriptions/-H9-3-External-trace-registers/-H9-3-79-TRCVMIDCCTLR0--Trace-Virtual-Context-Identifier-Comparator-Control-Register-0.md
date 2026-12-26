##### ​H9.3.79
TRCVMIDCCTLR0, Trace Virtual Context Identifier Comparator
Control Register 0

##### H9.3.79 TRCVMIDCCTLR0, Trace Virtual Context Identifier Comparator Control Register 0

The TRCVMIDCCTLR0 characteristics are:

Purpose  
Virtual Context Identifier Comparator mask values for the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-81-TRCVMIDCVR-n---Trace-Virtual-Context-Identifier-Comparator-Value-Register--n---n---0---7?lang=en#reg_ext_trcvmidcvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-81-TRCVMIDCVR-n---Trace-Virtual-Context-Identifier-Comparator-Value-Register--n---n---0---7?lang=en#reg_ext_trcvmidcvrn">TRCVMIDCVR&lt;n&gt;</a> registers, where n=0-3.

<!-- -->

Configuration  
External register TRCVMIDCCTLR0 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-70-TRCVMIDCCTLR0--Trace-Virtual-Context-Identifier-Comparator-Control-Register-0?lang=en#reg_aarch64_trcvmidcctlr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-70-TRCVMIDCCTLR0--Trace-Virtual-Context-Identifier-Comparator-Control-Register-0?lang=en#reg_aarch64_trcvmidcctlr0">TRCVMIDCCTLR0[31:0]</a>.

This register is present only when FEAT_ETE is implemented, FEAT_TRC_EXT is implemented, UInt(TRCIDR4.NUMVMIDC) \> `0x0`, and UInt(TRCIDR2.VMIDSIZE) \> 0. Otherwise, direct accesses to TRCVMIDCCTLR0 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCVMIDCCTLR0 is a 32-bit register.

###### Field descriptions

<div id="ext_trcvmidcctlr0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e48?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e48" />

</div>

<span id="fieldset_ext_trcvmidcctlr0_fieldset_0_comp3m">COMP3\[\<m\>\], bit \[m+24\], for m = 7 to 0</span>  
<span id="field_ext_trcvmidcctlr0_fieldset_0_comp3m_comp3m">When UInt(TRCIDR4.NUMVMIDC) \> 3:</span>  
TRCVMIDCVR3 mask control. Specifies the mask value that the trace unit applies to TRCVMIDCVR3. Each bit in this field corresponds to a byte in TRCVMIDCVR3.

| **COMP3\[\<m\>\]** | **Meaning**                                                                                                      |
|--------------------|------------------------------------------------------------------------------------------------------------------|
| `'0'`              | The trace unit includes TRCVMIDCVR3\[(m×8+7):(m×8)\] when it performs the Virtual context identifier comparison. |
| `'1'`              | The trace unit ignores TRCVMIDCVR3\[(m×8+7):(m×8)\] when it performs the Virtual context identifier comparison.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR2.VMIDSIZE), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<span id="field_ext_trcvmidcctlr0_fieldset_0_comp3m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trcvmidcctlr0_fieldset_0_comp2m">COMP2\[\<m\>\], bit \[m+16\], for m = 7 to 0</span>  
<span id="field_ext_trcvmidcctlr0_fieldset_0_comp2m_comp2m">When UInt(TRCIDR4.NUMVMIDC) \> 2:</span>  
TRCVMIDCVR2 mask control. Specifies the mask value that the trace unit applies to TRCVMIDCVR2. Each bit in this field corresponds to a byte in TRCVMIDCVR2.

| **COMP2\[\<m\>\]** | **Meaning**                                                                                                      |
|--------------------|------------------------------------------------------------------------------------------------------------------|
| `'0'`              | The trace unit includes TRCVMIDCVR2\[(m×8+7):(m×8)\] when it performs the Virtual context identifier comparison. |
| `'1'`              | The trace unit ignores TRCVMIDCVR2\[(m×8+7):(m×8)\] when it performs the Virtual context identifier comparison.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR2.VMIDSIZE), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<span id="field_ext_trcvmidcctlr0_fieldset_0_comp2m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trcvmidcctlr0_fieldset_0_comp1m">COMP1\[\<m\>\], bit \[m+8\], for m = 7 to 0</span>  
<span id="field_ext_trcvmidcctlr0_fieldset_0_comp1m_comp1m">When UInt(TRCIDR4.NUMVMIDC) \> 1:</span>  
TRCVMIDCVR1 mask control. Specifies the mask value that the trace unit applies to TRCVMIDCVR1. Each bit in this field corresponds to a byte in TRCVMIDCVR1.

| **COMP1\[\<m\>\]** | **Meaning**                                                                                                      |
|--------------------|------------------------------------------------------------------------------------------------------------------|
| `'0'`              | The trace unit includes TRCVMIDCVR1\[(m×8+7):(m×8)\] when it performs the Virtual context identifier comparison. |
| `'1'`              | The trace unit ignores TRCVMIDCVR1\[(m×8+7):(m×8)\] when it performs the Virtual context identifier comparison.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR2.VMIDSIZE), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<span id="field_ext_trcvmidcctlr0_fieldset_0_comp1m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trcvmidcctlr0_fieldset_0_comp0m">COMP0\[\<m\>\], bit \[m\], for m = 7 to 0</span>  
<span id="field_ext_trcvmidcctlr0_fieldset_0_comp0m_comp0m">When UInt(TRCIDR4.NUMVMIDC) \> 0:</span>  
TRCVMIDCVR0 mask control. Specifies the mask value that the trace unit applies to TRCVMIDCVR0. Each bit in this field corresponds to a byte in TRCVMIDCVR0.

| **COMP0\[\<m\>\]** | **Meaning**                                                                                                      |
|--------------------|------------------------------------------------------------------------------------------------------------------|
| `'0'`              | The trace unit includes TRCVMIDCVR0\[(m×8+7):(m×8)\] when it performs the Virtual context identifier comparison. |
| `'1'`              | The trace unit ignores TRCVMIDCVR0\[(m×8+7):(m×8)\] when it performs the Virtual context identifier comparison.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR2.VMIDSIZE), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<span id="field_ext_trcvmidcctlr0_fieldset_0_comp0m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TRCVMIDCCTLR0

If software uses the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-81-TRCVMIDCVR-n---Trace-Virtual-Context-Identifier-Comparator-Value-Register--n---n---0---7?lang=en#reg_ext_trcvmidcvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-81-TRCVMIDCVR-n---Trace-Virtual-Context-Identifier-Comparator-Value-Register--n---n---0---7?lang=en#reg_ext_trcvmidcvrn">TRCVMIDCVR&lt;n&gt;</a> registers, where n=0-3, then it must program this register.

If software sets a mask bit to 1 then it must program the relevant byte in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-81-TRCVMIDCVR-n---Trace-Virtual-Context-Identifier-Comparator-Value-Register--n---n---0---7?lang=en#reg_ext_trcvmidcvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-81-TRCVMIDCVR-n---Trace-Virtual-Context-Identifier-Comparator-Value-Register--n---n---0---7?lang=en#reg_ext_trcvmidcvrn">TRCVMIDCVR&lt;n&gt;</a> to `0x00`.

If any bit is 1 and the relevant byte in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-81-TRCVMIDCVR-n---Trace-Virtual-Context-Identifier-Comparator-Value-Register--n---n---0---7?lang=en#reg_ext_trcvmidcvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-81-TRCVMIDCVR-n---Trace-Virtual-Context-Identifier-Comparator-Value-Register--n---n---0---7?lang=en#reg_ext_trcvmidcvrn">TRCVMIDCVR&lt;n&gt;</a> is not `0x00`, the behavior of the Virtual Context Identifier Comparator is <span class="small">CONSTRAINED UNPREDICTABLE</span>. In this scenario the comparator might match unexpectedly or might not match.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

TRCVMIDCCTLR0 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance**  |
|---------------|------------|---------------|
| ETE           | `0x688`    | TRCVMIDCCTLR0 |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.

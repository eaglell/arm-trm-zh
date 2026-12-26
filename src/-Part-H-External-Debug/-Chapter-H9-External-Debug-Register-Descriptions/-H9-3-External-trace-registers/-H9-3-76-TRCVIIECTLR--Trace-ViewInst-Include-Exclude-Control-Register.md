##### ​H9.3.76
TRCVIIECTLR, Trace ViewInst Include/Exclude Control
Register

##### H9.3.76 TRCVIIECTLR, Trace ViewInst Include/Exclude Control Register

The TRCVIIECTLR characteristics are:

Purpose  
Use this to select, or read, the Address Range Comparators for the ViewInst include/exclude function.

<!-- -->

Configuration  
External register TRCVIIECTLR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-67-TRCVIIECTLR--Trace-ViewInst-Include-Exclude-Control-Register?lang=en#reg_aarch64_trcviiectlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-67-TRCVIIECTLR--Trace-ViewInst-Include-Exclude-Control-Register?lang=en#reg_aarch64_trcviiectlr">TRCVIIECTLR[31:0]</a>.

This register is present only when FEAT_ETE is implemented, FEAT_TRC_EXT is implemented, and UInt(TRCIDR4.NUMACPAIRS) \> 0. Otherwise, direct accesses to TRCVIIECTLR are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCVIIECTLR is a 32-bit register.

###### Field descriptions

<div id="ext_trcviiectlr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a555?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a555" />

</div>

<span id="field_ext_trcviiectlr_fieldset_0_reserved">Bits \[31:24\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcviiectlr_fieldset_0_excludem">EXCLUDE\[\<m\>\], bit \[m+16\], for m = 7 to 0</span>  
Exclude Address Range Comparator \<m\>. Selects whether Address Range Comparator \<m\> is in use with the ViewInst exclude function.

| **EXCLUDE\[\<m\>\]** | **Meaning**                                                                                                       |
|----------------------|-------------------------------------------------------------------------------------------------------------------|
| `'0'`                | The address range that Address Range Comparator \<m\> defines, is not selected for the ViewInst exclude function. |
| `'1'`                | The address range that Address Range Comparator \<m\> defines, is selected for the ViewInst exclude function.     |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR4.NUMACPAIRS), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<!-- -->

<span id="field_ext_TRCVIIECTLR_fieldset_0_Reserved">Bits \[15:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcviiectlr_fieldset_0_includem">INCLUDE\[\<m\>\], bit \[m\], for m = 7 to 0</span>  
Include Address Range Comparator \<m\>.

Selects whether Address Range Comparator \<m\> is in use with the ViewInst include function.

Selecting no comparators for the ViewInst include function indicates that all instructions are included by default.

The ViewInst exclude function then indicates which ranges are excluded.

| **INCLUDE\[\<m\>\]** | **Meaning**                                                                                                       |
|----------------------|-------------------------------------------------------------------------------------------------------------------|
| `'0'`                | The address range that Address Range Comparator \<m\> defines, is not selected for the ViewInst include function. |
| `'1'`                | The address range that Address Range Comparator \<m\> defines, is selected for the ViewInst include function.     |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR4.NUMACPAIRS), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

###### Accessing TRCVIIECTLR

Must be programmed if <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-37-TRCIDR4--Trace-ID-Register-4?lang=en#reg_ext_trcidr4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-37-TRCIDR4--Trace-ID-Register-4?lang=en#reg_ext_trcidr4">TRCIDR4</a>.NUMACPAIRS \> `'0000'`.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

TRCVIIECTLR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x084`    | TRCVIIECTLR  |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.

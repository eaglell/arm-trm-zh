##### ​H9.3.78
TRCVISSCTLR, Trace ViewInst Start/Stop Control Register

##### H9.3.78 TRCVISSCTLR, Trace ViewInst Start/Stop Control Register

The TRCVISSCTLR characteristics are:

Purpose  
Use this to select, or read, the Single Address Comparators for the ViewInst start/stop function.

<!-- -->

Configuration  
External register TRCVISSCTLR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-69-TRCVISSCTLR--Trace-ViewInst-Start-Stop-Control-Register?lang=en#reg_aarch64_trcvissctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-69-TRCVISSCTLR--Trace-ViewInst-Start-Stop-Control-Register?lang=en#reg_aarch64_trcvissctlr">TRCVISSCTLR[31:0]</a>.

This register is present only when FEAT_ETE is implemented, FEAT_TRC_EXT is implemented, and UInt(TRCIDR4.NUMACPAIRS) \> 0. Otherwise, direct accesses to TRCVISSCTLR are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCVISSCTLR is a 32-bit register.

###### Field descriptions

<div id="ext_trcvissctlr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a782?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a782" />

</div>

<span id="field_ext_trcvissctlr_fieldset_0_stopm">STOP\[\<m\>\], bit \[m+16\], for m = 15 to 0</span>  
Selects whether Single Address Comparator \<m\> is used with the ViewInst start/stop function for the purpose of stopping trace.

| **STOP\[\<m\>\]** | **Meaning**                                                             |
|-------------------|-------------------------------------------------------------------------|
| `'0'`             | The Single Address Comparator \<m\> is not selected as a stop resource. |
| `'1'`             | The Single Address Comparator \<m\> is selected as a stop resource.     |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR4.NUMACPAIRS) \* 2, access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<!-- -->

<span id="field_ext_trcvissctlr_fieldset_0_startm">START\[\<m\>\], bit \[m\], for m = 15 to 0</span>  
Selects whether Single Address Comparator \<m\> is used with the ViewInst start/stop function for the purpose of starting trace.

| **START\[\<m\>\]** | **Meaning**                                                              |
|--------------------|--------------------------------------------------------------------------|
| `'0'`              | The Single Address Comparator \<m\> is not selected as a start resource. |
| `'1'`              | The Single Address Comparator \<m\> is selected as a start resource.     |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR4.NUMACPAIRS) \* 2, access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

###### Accessing TRCVISSCTLR

Must be programmed if <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-37-TRCIDR4--Trace-ID-Register-4?lang=en#reg_ext_trcidr4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-37-TRCIDR4--Trace-ID-Register-4?lang=en#reg_ext_trcidr4">TRCIDR4</a>.NUMACPAIRS \> `'0000'`.

For any 2 comparators selected for the ViewInst start/stop function, the comparator containing the lower address must be a lower numbered comparator.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

TRCVISSCTLR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x088`    | TRCVISSCTLR  |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.

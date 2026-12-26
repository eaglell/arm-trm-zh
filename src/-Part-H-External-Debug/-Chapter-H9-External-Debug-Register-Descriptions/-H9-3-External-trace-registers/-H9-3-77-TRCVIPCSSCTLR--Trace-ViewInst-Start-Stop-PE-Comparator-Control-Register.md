##### ​H9.3.77
TRCVIPCSSCTLR, Trace ViewInst Start/Stop PE Comparator Control
Register

##### H9.3.77 TRCVIPCSSCTLR, Trace ViewInst Start/Stop PE Comparator Control Register

The TRCVIPCSSCTLR characteristics are:

Purpose  
Use this to select, or read, which PE Comparator Inputs can control the ViewInst start/stop function.

<!-- -->

Configuration  
External register TRCVIPCSSCTLR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-68-TRCVIPCSSCTLR--Trace-ViewInst-Start-Stop-PE-Comparator-Control-Register?lang=en#reg_aarch64_trcvipcssctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-68-TRCVIPCSSCTLR--Trace-ViewInst-Start-Stop-PE-Comparator-Control-Register?lang=en#reg_aarch64_trcvipcssctlr">TRCVIPCSSCTLR[31:0]</a>.

This register is present only when FEAT_ETE is implemented, FEAT_TRC_EXT is implemented, and UInt(TRCIDR4.NUMPC) \> 0. Otherwise, direct accesses to TRCVIPCSSCTLR are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCVIPCSSCTLR is a 32-bit register.

###### Field descriptions

<div id="ext_trcvipcssctlr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a2ad?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a2ad" />

</div>

<span id="field_ext_trcvipcssctlr_fieldset_0_reserved">Bits \[31:24\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcvipcssctlr_fieldset_0_stopm">STOP\[\<m\>\], bit \[m+16\], for m = 7 to 0</span>  
Selects whether PE Comparator Input \<m\> is in use with the ViewInst start/stop function for the purpose of stopping trace.

| **STOP\[\<m\>\]** | **Meaning**                                                       |
|-------------------|-------------------------------------------------------------------|
| `'0'`             | The PE Comparator Input \<m\> is not selected as a stop resource. |
| `'1'`             | The PE Comparator Input \<m\> is selected as a stop resource.     |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR4.NUMPC), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

<!-- -->

<span id="field_ext_TRCVIPCSSCTLR_fieldset_0_Reserved">Bits \[15:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcvipcssctlr_fieldset_0_startm">START\[\<m\>\], bit \[m\], for m = 7 to 0</span>  
Selects whether PE Comparator Input \<m\> is in use with the ViewInst start/stop function for the purpose of starting trace.

| **START\[\<m\>\]** | **Meaning**                                                        |
|--------------------|--------------------------------------------------------------------|
| `'0'`              | The PE Comparator Input \<m\> is not selected as a start resource. |
| `'1'`              | The PE Comparator Input \<m\> is selected as a start resource.     |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR4.NUMPC), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

###### Accessing TRCVIPCSSCTLR

Must be programmed if <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-37-TRCIDR4--Trace-ID-Register-4?lang=en#reg_ext_trcidr4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-37-TRCIDR4--Trace-ID-Register-4?lang=en#reg_ext_trcidr4">TRCIDR4</a>.NUMPC != `'0000'`.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

TRCVIPCSSCTLR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance**  |
|---------------|------------|---------------|
| ETE           | `0x08C`    | TRCVIPCSSCTLR |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.

##### ​H9.3.49
TRCOSLSR, Trace OS Lock Status Register

##### H9.3.49 TRCOSLSR, Trace OS Lock Status Register

The TRCOSLSR characteristics are:

Purpose  
Returns the status of the Trace OS Lock.

<!-- -->

Configuration  
External register TRCOSLSR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-50-TRCOSLSR--Trace-OS-Lock-Status-Register?lang=en#reg_aarch64_trcoslsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-50-TRCOSLSR--Trace-OS-Lock-Status-Register?lang=en#reg_aarch64_trcoslsr">TRCOSLSR[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCOSLSR are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCOSLSR is a 32-bit register.

###### Field descriptions

<div id="ext_trcoslsr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8996d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8996d" />

</div>

<span id="field_ext_trcoslsr_fieldset_0_reserved">Bits \[31:5\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcoslsr_fieldset_0_oslm">OSLM, bits \[4:3, 0\]</span>  
The OSLM field is split as follows:

- OSLM\[2:1\] is bits\[4:3\].
- OSLM\[0\] is bit\[0\].

OS Lock model.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **OSLM** | **Meaning**                                                                           |
|----------|---------------------------------------------------------------------------------------|
| `'000'`  | Trace OS Lock is not implemented.                                                     |
| `'010'`  | Trace OS Lock is implemented.                                                         |
| `'100'`  | Trace OS Lock is not implemented, and the trace unit is controlled by the PE OS Lock. |

All other values are reserved.

When FEAT_ETE is implemented, the values `'000'` and `'010'` are not permitted.

Access to this field is RO.

<!-- -->

<span id="field_ext_TRCOSLSR_fieldset_0_Reserved">Bit \[2\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcoslsr_fieldset_0_oslk">OSLK, bit \[1\]</span>  
OS Lock status.

| **OSLK** | **Meaning**              |
|----------|--------------------------|
| `'0'`    | The OS Lock is unlocked. |
| `'1'`    | The OS Lock is locked.   |

When FEAT_ETE is implemented, this field indicates the state of the PE OS Lock.

When FEAT_ETMv4 is implemented, this field indicates the state of the Trace OS Lock.

###### Accessing TRCOSLSR

External debugger accesses to this register are unaffected by the OS Lock.

TRCOSLSR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x304`    | TRCOSLSR     |

Accessible as follows:

- When !AllowExternalTraceAccess(addrdesc) or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.

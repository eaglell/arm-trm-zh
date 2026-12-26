##### ​H9.3.71
TRCSTATR, Trace Status Register

##### H9.3.71 TRCSTATR, Trace Status Register

The TRCSTATR characteristics are:

Purpose  
Returns the trace unit status.

<!-- -->

Configuration  
External register TRCSTATR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-62-TRCSTATR--Trace-Status-Register?lang=en#reg_aarch64_trcstatr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-62-TRCSTATR--Trace-Status-Register?lang=en#reg_aarch64_trcstatr">TRCSTATR[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCSTATR are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCSTATR is a 32-bit register.

###### Field descriptions

<div id="ext_trcstatr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8acc2?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8acc2" />

</div>

<span id="field_ext_trcstatr_fieldset_0_reserved">Bits \[31:2\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcstatr_fieldset_0_pmstable">PMSTABLE, bit \[1\]</span>  
Programmers’ model stable.

| **PMSTABLE** | **Meaning**                           |
|--------------|---------------------------------------|
| `'0'`        | The programmers’ model is not stable. |
| `'1'`        | The programmers’ model is stable.     |

Accessing this field has the following behavior:

- Access to this field is UNKNOWN/WI if all of the following are true:
  - TRCPRGCTLR.EN == `'1'`.
  - !OSLockStatus().
- Otherwise, access to this field is RO.

<!-- -->

<span id="field_ext_trcstatr_fieldset_0_idle">IDLE, bit \[0\]</span>  
Idle status.

| **IDLE** | **Meaning**                 |
|----------|-----------------------------|
| `'0'`    | The trace unit is not idle. |
| `'1'`    | The trace unit is idle.     |

###### Accessing TRCSTATR

TRCSTATR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x00C`    | TRCSTATR     |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.

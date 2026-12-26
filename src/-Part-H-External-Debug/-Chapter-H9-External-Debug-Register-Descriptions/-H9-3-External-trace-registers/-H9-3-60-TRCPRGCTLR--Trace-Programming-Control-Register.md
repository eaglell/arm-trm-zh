##### ​H9.3.60
TRCPRGCTLR, Trace Programming Control Register

##### H9.3.60 TRCPRGCTLR, Trace Programming Control Register

The TRCPRGCTLR characteristics are:

Purpose  
Enables the trace unit.

<!-- -->

Configuration  
External register TRCPRGCTLR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-51-TRCPRGCTLR--Trace-Programming-Control-Register?lang=en#reg_aarch64_trcprgctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-51-TRCPRGCTLR--Trace-Programming-Control-Register?lang=en#reg_aarch64_trcprgctlr">TRCPRGCTLR[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCPRGCTLR are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCPRGCTLR is a 32-bit register.

###### Field descriptions

<div id="ext_trcprgctlr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8afd4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8afd4" />

</div>

<span id="field_ext_trcprgctlr_fieldset_0_reserved">Bits \[31:1\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcprgctlr_fieldset_0_en">EN, bit \[0\]</span>  
Trace unit enable.

| **EN** | **Meaning**                 |
|--------|-----------------------------|
| `'0'`  | The trace unit is disabled. |
| `'1'`  | The trace unit is enabled.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to `'0'`.

###### Accessing TRCPRGCTLR

Must be programmed.

TRCPRGCTLR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x004`    | TRCPRGCTLR   |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.

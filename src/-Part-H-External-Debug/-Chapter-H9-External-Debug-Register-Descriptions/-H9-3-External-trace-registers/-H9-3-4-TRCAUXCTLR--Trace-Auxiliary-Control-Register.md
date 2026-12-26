##### ​H9.3.4
TRCAUXCTLR, Trace Auxiliary Control Register

##### H9.3.4 TRCAUXCTLR, Trace Auxiliary Control Register

The TRCAUXCTLR characteristics are:

Purpose  
The function of this register is <span class="small">IMPLEMENTATION DEFINED</span>.

<!-- -->

Configuration  
External register TRCAUXCTLR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-14-TRCAUXCTLR--Trace-Auxiliary-Control-Register?lang=en#reg_aarch64_trcauxctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-14-TRCAUXCTLR--Trace-Auxiliary-Control-Register?lang=en#reg_aarch64_trcauxctlr">TRCAUXCTLR[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCAUXCTLR are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCAUXCTLR is a 32-bit register.

###### Field descriptions

<div id="ext_trcauxctlr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8adef?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8adef" />

</div>

<span id="field_ext_trcauxctlr_fieldset_0_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[31:0\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

This field reads as an <span class="small">IMPLEMENTATION DEFINED</span> value and writes to this field have <span class="small">IMPLEMENTATION DEFINED</span> behavior.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to the expression `0x00000000`.

###### Accessing TRCAUXCTLR

If this register is nonzero then it might cause the behavior of a trace unit to contradict this architecture specification. See the documentation of the specific implementation for information about the <span class="small">IMPLEMENTATION DEFINED</span> support for this register.

TRCAUXCTLR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x018`    | TRCAUXCTLR   |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.

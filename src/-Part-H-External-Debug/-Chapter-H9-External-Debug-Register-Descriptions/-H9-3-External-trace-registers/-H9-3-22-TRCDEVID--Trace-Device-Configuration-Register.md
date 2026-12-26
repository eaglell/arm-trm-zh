##### ​H9.3.22
TRCDEVID, Trace Device Configuration Register

##### H9.3.22 TRCDEVID, Trace Device Configuration Register

The TRCDEVID characteristics are:

Purpose  
Provides discovery information for the component.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
External register TRCDEVID bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-27-TRCDEVID--Trace-Device-Configuration-Register?lang=en#reg_aarch64_trcdevid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-27-TRCDEVID--Trace-Device-Configuration-Register?lang=en#reg_aarch64_trcdevid">TRCDEVID[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCDEVID are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCDEVID is a 32-bit register.

###### Field descriptions

<div id="ext_trcdevid_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b200?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b200" />

</div>

<span id="field_ext_trcdevid_fieldset_0_reserved">Bits \[31:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TRCDEVID

External debugger accesses to this register are unaffected by the OS Lock.

TRCDEVID can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0xFC8`    | TRCDEVID     |

Accessible as follows:

- When !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.

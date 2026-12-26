##### ​H9.3.25
TRCDEVTYPE, Trace Device Type Register

##### H9.3.25 TRCDEVTYPE, Trace Device Type Register

The TRCDEVTYPE characteristics are:

Purpose  
Provides discovery information for the component. If the part number field is not recognized, a debugger can report the information that is provided by TRCDEVTYPE about the component instead.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCDEVTYPE are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCDEVTYPE is a 32-bit register.

###### Field descriptions

<div id="ext_trcdevtype_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b053?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b053" />

</div>

<span id="field_ext_trcdevtype_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcdevtype_fieldset_0_sub">SUB, bits \[7:4\]</span>  
Component sub-type.

| **SUB**  | **Meaning**                                               |
|----------|-----------------------------------------------------------|
| `'0001'` | When MAJOR == `0x3` (Trace source): Associated with a PE. |

This field reads as `0x1`.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcdevtype_fieldset_0_major">MAJOR, bits \[3:0\]</span>  
Component major type.

| **MAJOR** | **Meaning**   |
|-----------|---------------|
| `'0011'`  | Trace source. |

Other values are defined by the CoreSight Architecture.

This field reads as `0x3`.

Access to this field is RO.

###### Accessing TRCDEVTYPE

External debugger accesses to this register are unaffected by the OS Lock.

TRCDEVTYPE can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0xFCC`    | TRCDEVTYPE   |

Accessible as follows:

- When !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.

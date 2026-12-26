##### ​H9.4.13
TRBDEVTYPE, Device Type Register

##### H9.4.13 TRBDEVTYPE, Device Type Register

The TRBDEVTYPE characteristics are:

Purpose  
Provides discovery information for the component. If the part number field is not recognized, a debugger can report the information that is provided by TRBDEVTYPE about the component instead.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
TRBDEVTYPE is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBDEVTYPE are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRBDEVTYPE is a 32-bit register.

###### Field descriptions

<div id="ext_trbdevtype_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b2c6?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b2c6" />

</div>

<span id="field_ext_trbdevtype_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trbdevtype_fieldset_0_sub">SUB, bits \[7:4\]</span>  
Component sub-type.

| **SUB**  | **Meaning**                                               |
|----------|-----------------------------------------------------------|
| `'0010'` | When MAJOR == `0x1` (Trace sink), Trace buffer or router. |

This field reads as `0x2`.

Access to this field is RO.

<!-- -->

<span id="field_ext_trbdevtype_fieldset_0_major">MAJOR, bits \[3:0\]</span>  
Component major type.

| **MAJOR** | **Meaning** |
|-----------|-------------|
| `'0001'`  | Trace sink. |

This field reads as `0x1`.

Access to this field is RO.

###### Accessing TRBDEVTYPE

TRBDEVTYPE can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| TRBE          | `0xFCC`    | TRBDEVTYPE   |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.

##### ​H9.4.28
TRBPIDR7, Peripheral Identification Register 7

##### H9.4.28 TRBPIDR7, Peripheral Identification Register 7

The TRBPIDR7 characteristics are:

Purpose  
Provides discovery information about the component.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
TRBPIDR7 is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBPIDR7 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRBPIDR7 is a 32-bit register.

###### Field descriptions

<div id="ext_trbpidr7_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab20?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab20" />

</div>

<span id="field_ext_trbpidr7_fieldset_0_reserved">Bits \[31:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TRBPIDR7

TRBPIDR7 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| TRBE          | `0xFDC`    | TRBPIDR7     |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
